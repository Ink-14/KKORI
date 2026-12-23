use std::collections::VecDeque;
use std::cmp::Ordering;

use pyo3::prelude::*;
use pyo3::types::PyList;
use rustc_hash::{FxHashMap, FxHashSet};
use rayon::prelude::*;

use crate::engine_interface::{EnrichedToken, Condition, SpacingRule, TAG2IDX, BATCHIM2IDX};
use crate::py_types::*;

const ROOT: usize = 0;

struct Transition {
    condition: Condition,
    target_node: usize,
    spacing_rule: SpacingRule,
    is_optional: bool,
    is_context: bool,
}

impl Transition {
    fn new(condition: Condition, target_node: usize, spacing_rule: SpacingRule, is_optional: bool, is_context: bool) -> Self {
        Transition { condition, target_node, spacing_rule, is_optional, is_context }
    }
}

struct TransitionTable {
    tag_transitions: FxHashMap<u8, Vec<usize>>,
    form_transitions: FxHashMap<u32, Vec<usize>>,
    form_and_tag_transitions: FxHashMap<u32, Vec<usize>>,
    batchim_transitions: Option<Box<[Option<Vec<usize>>; 29]>>,
    any_batchim_transitions: Vec<usize>,
    fallback_transitions: Vec<usize>,
}

impl TransitionTable {
    fn new() -> Self {
        TransitionTable {
            tag_transitions: FxHashMap::default(),
            form_transitions: FxHashMap::default(),
            form_and_tag_transitions: FxHashMap::default(),
            batchim_transitions: None,
            any_batchim_transitions: Vec::new(),
            fallback_transitions: Vec::new(),
        }
    }

    fn find_transition(&self, transitions: &[Transition], cond: &Condition, spacing: &SpacingRule, is_optional: bool, is_context: bool) -> Option<usize> {
        let candidates: &[usize] = match cond {
            Condition::Tag(tag) => self.tag_transitions.get(tag).map_or(&[], |v| v.as_slice()),
            Condition::Form(form) => self.form_transitions.get(form).map_or(&[], |v| v.as_slice()),
            Condition::FormTag(ft) => self.form_and_tag_transitions.get(ft).map_or(&[], |v| v.as_slice()),
            Condition::Batchim(b) => {
                self.batchim_transitions.as_deref()
                    .and_then(|arr| arr[*b as usize].as_deref())
                    .unwrap_or(&[])
            }
            Condition::AnyBatchim => &self.any_batchim_transitions,
            _ => {
                return self.fallback_transitions.iter().copied().find(|&ti| {
                    let t = &transitions[ti];
                    t.condition == *cond && t.spacing_rule == *spacing && t.is_optional == is_optional && t.is_context == is_context
                });
            }
        };

        candidates.iter().copied().find(|&ti| {
            let t = &transitions[ti];
            t.spacing_rule == *spacing && t.is_optional == is_optional && t.is_context == is_context
        })
    }

    fn add_transition_idx(&mut self, cond: Condition, trans_idx: usize) {
        match cond {
            Condition::Tag(tag) => {
                self.tag_transitions.entry(tag).or_default().push(trans_idx);
            }
            Condition::Form(form) => {
                self.form_transitions.entry(form).or_default().push(trans_idx);
            }
            Condition::FormTag(form_tag) => {
                self.form_and_tag_transitions.entry(form_tag).or_default().push(trans_idx);
            }
            Condition::Batchim(b) => {
                let arr = self.batchim_transitions.get_or_insert_with(|| Box::new(std::array::from_fn(|_| None)));
                arr[b as usize].get_or_insert_with(Vec::new).push(trans_idx);
            }
            Condition::AnyBatchim => {
                self.any_batchim_transitions.push(trans_idx);
            }
            _ => {
                self.fallback_transitions.push(trans_idx);
            }
        }
    }

    // Public map capacity approximates entry storage; Vec headers are in entries/slots.
    // Excludes hash control bytes and allocator overhead.
    fn estimated_heap_bytes(&self) -> usize {
        use std::mem::size_of;
        fn map_bytes<K>(map: &FxHashMap<K, Vec<usize>>) -> usize {
            map.capacity() * size_of::<(K, Vec<usize>)>()
                + map.values().map(|v| v.capacity() * size_of::<usize>()).sum::<usize>()
        }
        map_bytes(&self.tag_transitions)
            + map_bytes(&self.form_transitions)
            + map_bytes(&self.form_and_tag_transitions)
            + self.batchim_transitions.as_ref().map_or(0, |arr| {
                size_of::<[Option<Vec<usize>>; 29]>()
                    + arr.iter().flatten().map(|v| v.capacity() * size_of::<usize>()).sum::<usize>()
            })
            + (self.any_batchim_transitions.capacity() + self.fallback_transitions.capacity()) * size_of::<usize>()
    }

    fn shrink_to_fit(&mut self) {
        for v in self.tag_transitions.values_mut() {
            v.shrink_to_fit();
        }
        self.tag_transitions.shrink_to_fit();

        for v in self.form_transitions.values_mut() {
            v.shrink_to_fit();
        }
        self.form_transitions.shrink_to_fit();

        for v in self.form_and_tag_transitions.values_mut() {
            v.shrink_to_fit();
        }
        self.form_and_tag_transitions.shrink_to_fit();

        if let Some(arr) = self.batchim_transitions.as_deref_mut() {
            for slot in arr.iter_mut() {
                if let Some(v) = slot {
                    v.shrink_to_fit();
                }
            }
        }

        self.any_batchim_transitions.shrink_to_fit();
        self.fallback_transitions.shrink_to_fit();
    }

    fn iter_all_transitions(&self) -> impl Iterator<Item = &usize> {
        let batchim_iter = self.batchim_transitions
            .iter()
            .flat_map(|arr| arr.iter())
            .flat_map(|slot| slot.iter())
            .flat_map(|v| v.iter());

        self.fallback_transitions.iter()
            .chain(self.any_batchim_transitions.iter())
            .chain(self.tag_transitions.values().flat_map(|v| v.iter()))
            .chain(self.form_transitions.values().flat_map(|v| v.iter()))
            .chain(self.form_and_tag_transitions.values().flat_map(|v| v.iter()))
            .chain(batchim_iter)
    }
}

#[derive(Clone, Copy)]
enum Outgoing {
    Empty,
    One(usize),
    Many(usize),
}

struct RuleNode {
    match_id: Option<u32>,
    outgoing: Outgoing,
}

impl RuleNode {
    fn new() -> Self {
        Self { match_id: None, outgoing: Outgoing::Empty }
    }

    // No allocation; Many retains the original bucket traversal order.
    fn iter_all_transitions<'a>(&'a self, tables: &'a [TransitionTable]) -> impl Iterator<Item = &'a usize> {
        let one = match &self.outgoing { Outgoing::One(ti) => Some(ti), _ => None };
        let many = match self.outgoing { Outgoing::Many(ti) => Some(&tables[ti]), _ => None };
        one.into_iter().chain(many.into_iter().flat_map(TransitionTable::iter_all_transitions))
    }
}

#[derive(Clone, Copy)]
struct RuleError {
    match_id: u32,
    start_token_idx: u32,
    end_token_idx: u32,
}

impl From<RuleError> for (u32, u32, u32) {
    fn from(e: RuleError) -> Self {
        (e.match_id, e.start_token_idx, e.end_token_idx)
    }
}

// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// RuleCheckerBuilder
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

#[pyclass]
pub struct RuleCheckerBuilder {
    nodes: Vec<RuleNode>,
    transitions: Vec<Transition>,
    tables: Vec<TransitionTable>,
    form_map: FxHashMap<String, u32>,
    lemma_map: FxHashMap<String, u16>,
    english_batchim: FxHashMap<String, u8>,
}

#[pymethods]
impl RuleCheckerBuilder {
    #[new]
    pub fn new() -> Self {
        let mut builder = RuleCheckerBuilder {
            nodes: Vec::new(),
            transitions: Vec::new(),
            tables: Vec::new(),
            form_map: FxHashMap::default(),
            lemma_map: FxHashMap::default(),
            english_batchim: FxHashMap::default(),
        };
        builder.add_node();
        builder.form_map.insert("__UNK__".to_string(), 0u32);
        builder.lemma_map.insert("__UNK__".to_string(), 0u16);
        builder
    }

    pub fn set_english_pronunciations(&mut self, pronunciations: Vec<(String, String)>) {
        self.english_batchim = pronunciations.into_iter().map(|(word, pronunciation)| {
            (word.to_ascii_lowercase(), RuleChecker::get_hangul_batchim(&pronunciation))
        }).collect();
    }

    pub fn add_rule(
        &mut self,
        py: Python,
        steps: Vec<(PyObject, PyObject, bool, bool)>,
        match_id: u32,
    ) -> PyResult<()> {
        if steps.is_empty() { return Ok(()); }

        let mut current: usize = 0;

        for (cond_obj, spacing_obj, is_optional, is_context) in &steps {
            let spacing = match spacing_obj.extract::<i32>(py)? {
                0 => SpacingRule::ANY,
                1 => SpacingRule::SPACED,
                2 => SpacingRule::ATTACHED,
                3 => SpacingRule::OVERLAPPED,
                v => return Err(PyErr::new::<pyo3::exceptions::PyValueError, _>(
                    format!("unknown SpacingRule: {v}")
                )),
            };

            let cond = self.intern_condition(py, cond_obj)?;
            current = self.get_or_create_next_node(current, cond, spacing, *is_optional, *is_context);
        }

        self.nodes[current].match_id = Some(match_id);
        Ok(())
    }

    pub fn build(&mut self) -> RuleChecker {
        let mut optional_closure = self.compute_optional_closure();
        let mut eof_closure      = self.compute_eof_closure();
        let mut bos_epsilon      = self.compute_bos_epsilon();

        let mut nodes = std::mem::take(&mut self.nodes);
        let mut transitions = std::mem::take(&mut self.transitions);
        let mut tables = std::mem::take(&mut self.tables);
        let mut form_dict = std::mem::take(&mut self.form_map);
        let mut lemma_dict = std::mem::take(&mut self.lemma_map);

        for table in &mut tables {
            table.shrink_to_fit();
        }
        tables.shrink_to_fit();
        nodes.shrink_to_fit();
        transitions.shrink_to_fit();
        for closure in &mut optional_closure {
            closure.shrink_to_fit();
        }
        optional_closure.shrink_to_fit();
        for closure in &mut eof_closure {
            closure.shrink_to_fit();
        }
        eof_closure.shrink_to_fit();
        bos_epsilon.shrink_to_fit();
        form_dict.shrink_to_fit();
        lemma_dict.shrink_to_fit();

        RuleChecker {
            nodes,
            transitions,
            tables,
            optional_closure,
            eof_closure,
            bos_epsilon,
            form_dict,
            lemma_dict,
            english_batchim: std::mem::take(&mut self.english_batchim),
        }
    }
}

impl RuleCheckerBuilder {
    fn add_node(&mut self) -> usize {
        let id = self.nodes.len();
        self.nodes.push(RuleNode::new());
        id
    }

    fn get_or_create_next_node(&mut self, node_idx: usize, cond: Condition, spacing: SpacingRule, is_optional: bool, is_context: bool) -> usize {
        let existing = match self.nodes[node_idx].outgoing {
            Outgoing::Empty => None,
            Outgoing::One(ti) => {
                let t = &self.transitions[ti];
                (t.condition == cond && t.spacing_rule == spacing
                    && t.is_optional == is_optional && t.is_context == is_context).then_some(ti)
            }
            Outgoing::Many(table_idx) => self.tables[table_idx].find_transition(
                &self.transitions, &cond, &spacing, is_optional, is_context),
        };

        if let Some(trans_idx) = existing {
            return self.transitions[trans_idx].target_node;
        }

        let next_node_idx = self.add_node();
        let trans_idx = self.transitions.len();
        self.transitions.push(Transition::new(cond.clone(), next_node_idx, spacing, is_optional, is_context));
        self.nodes[node_idx].outgoing = match self.nodes[node_idx].outgoing {
            Outgoing::Empty => Outgoing::One(trans_idx),
            Outgoing::One(old_idx) => {
                let mut table = TransitionTable::new();
                table.add_transition_idx(self.transitions[old_idx].condition.clone(), old_idx);
                table.add_transition_idx(cond, trans_idx);
                let table_idx = self.tables.len();
                self.tables.push(table);
                Outgoing::Many(table_idx)
            }
            Outgoing::Many(table_idx) => {
                self.tables[table_idx].add_transition_idx(cond, trans_idx);
                Outgoing::Many(table_idx)
            }
        };
        next_node_idx
    }

    fn compute_optional_closure(&self) -> Vec<Vec<usize>> {
        let n = self.nodes.len();
        let mut closures: Vec<Vec<usize>> = vec![Vec::new(); n];

        let mut seen = vec![0usize; n];
        let mut stamp = 1usize;

        for node_idx in (0..n).rev() {
            let mut closure = Vec::new();

            seen[node_idx] = stamp;
            closure.push(node_idx);

            for &trans_idx in self.nodes[node_idx].iter_all_transitions(&self.tables) {
                let trans = &self.transitions[trans_idx];

                if trans.is_optional {
                    debug_assert!(
                        trans.target_node > node_idx,
                        "optional closure assumes acyclic forward node indices"
                    );

                    for &reachable in &closures[trans.target_node] {
                        if seen[reachable] != stamp {
                            seen[reachable] = stamp;
                            closure.push(reachable);
                        }
                    }
                }
            }

            closures[node_idx] = closure;
            stamp += 1;
        }

        closures
    }

    fn compute_eof_closure(&self) -> Vec<Vec<usize>> {
        let n = self.nodes.len();
        let mut eof_closure: Vec<Vec<usize>> = Vec::with_capacity(n);

        for node_idx in 0..n {
            let mut closure: FxHashSet<usize> = FxHashSet::default();
            closure.insert(node_idx);
            let mut queue: VecDeque<usize> = VecDeque::from([node_idx]);

            while let Some(current) = queue.pop_front() {
                for &trans_idx in self.nodes[current].iter_all_transitions(&self.tables) {
                    let trans = &self.transitions[trans_idx];
                    let is_not_any = matches!(&trans.condition, Condition::Not(_))
                        && trans.spacing_rule == SpacingRule::ANY
                        && trans.is_context;

                    if (trans.is_optional || is_not_any) && !closure.contains(&trans.target_node) {
                        closure.insert(trans.target_node);
                        queue.push_back(trans.target_node);
                    }
                }
            }

            eof_closure.push(closure.into_iter().collect());
        }

        eof_closure
    }

    fn compute_bos_epsilon(&self) -> Vec<usize> {
        let mut result: FxHashSet<usize> = FxHashSet::default();
        let mut queue: VecDeque<usize> = VecDeque::new();

        for &trans_idx in self.nodes[ROOT].iter_all_transitions(&self.tables) {
            let trans = &self.transitions[trans_idx];
            if matches!(&trans.condition, Condition::Not(_))
                && trans.spacing_rule == SpacingRule::ANY
                && trans.is_context
                && result.insert(trans.target_node)
            {
                queue.push_back(trans.target_node);
            }
        }

        while let Some(current) = queue.pop_front() {
            for &trans_idx in self.nodes[current].iter_all_transitions(&self.tables) {
                let trans = &self.transitions[trans_idx];
                if matches!(&trans.condition, Condition::Not(_))
                    && trans.spacing_rule == SpacingRule::ANY
                    && trans.is_context
                    && result.insert(trans.target_node)
                {
                    queue.push_back(trans.target_node);
                }
            }
        }

        result.into_iter().collect()
    }

    fn intern_condition(&mut self, py: Python, obj: &PyObject) -> PyResult<Condition> {
        let obj = obj.bind(py);

        if let Ok(c) = obj.downcast::<TagCondition>() {
            let borrowed = c.borrow();
            let idx = TAG2IDX.get(borrowed.tag.as_str())
                .copied()
                .ok_or_else(|| PyErr::new::<pyo3::exceptions::PyValueError, _>(
                    format!("unknown tag: {}", borrowed.tag)
                ))?;
            return Ok(Condition::Tag(idx));
        }

        if let Ok(c) = obj.downcast::<FormCondition>() {
            let form = c.borrow().form.clone();
            let next = self.form_map.len() as u32;
            let idx = *self.form_map.entry(form).or_insert(next);
            return Ok(Condition::Form(idx));
        }

        if let Ok(c) = obj.downcast::<TagAndFormCondition>() {
            let b = c.borrow();
            let tag_idx = TAG2IDX.get(b.tag.as_str())
                .copied()
                .ok_or_else(|| PyErr::new::<pyo3::exceptions::PyValueError, _>(
                    format!("unknown tag: {}", b.tag)
                ))?;
            let form = b.form.clone();
            drop(b);
            let next = self.form_map.len() as u32;
            let form_idx = *self.form_map.entry(form).or_insert(next);
            return Ok(Condition::FormTag((form_idx << 7) | tag_idx as u32));
        }

        if let Ok(c) = obj.downcast::<LemmaCondition>() {
            let lemma = c.borrow().lemma.clone();
            let next = self.lemma_map.len() as u16;
            let idx = *self.lemma_map.entry(lemma).or_insert(next);
            return Ok(Condition::Lemma(idx));
        }

        if obj.downcast::<AnyCondition>().is_ok() {
            return Ok(Condition::Any);
        }
        if obj.downcast::<AnyBatchimCondition>().is_ok() {
            return Ok(Condition::AnyBatchim);
        }
        if obj.downcast::<FirstTokenCondition>().is_ok() {
            return Ok(Condition::First);
        }

        if let Ok(c) = obj.downcast::<BatchimCondition>() {
            let borrowed = c.borrow();
            let idx = BATCHIM2IDX.get(borrowed.batchim.as_str())
                .copied()
                .ok_or_else(|| PyErr::new::<pyo3::exceptions::PyValueError, _>(
                    format!("unknown batchim: {}", borrowed.batchim)
                ))?;
            return Ok(Condition::Batchim(idx));
        }

        if let Ok(c) = obj.downcast::<LengthCondition>() {
            return Ok(Condition::Length(c.borrow().length));
        }

        if let Ok(c) = obj.downcast::<LengthLongerCondition>() {
            return Ok(Condition::LengthLonger(c.borrow().length));
        }

        if let Ok(c) = obj.downcast::<TagSetCondition>() {
            let tags = c.borrow().tags.iter()
                .map(|t| TAG2IDX.get(t.as_str()).copied()
                    .ok_or_else(|| PyErr::new::<pyo3::exceptions::PyValueError, _>(
                        format!("unknown tag: {t}")
                    )))
                .collect::<PyResult<Vec<u8>>>()?;
            return Ok(Condition::tag_set(tags));
        }

        if let Ok(c) = obj.downcast::<FormSetCondition>() {
            let forms = c.borrow().forms.iter()
                .map(|f| {
                    let next = self.form_map.len() as u32;
                    *self.form_map.entry(f.clone()).or_insert(next)
                })
                .collect();
            return Ok(Condition::form_set(forms));
        }

        if let Ok(c) = obj.downcast::<AndCondition>() {
            let conditions: Vec<PyObject> = c.borrow().conditions.iter()
                .map(|o| o.clone_ref(py))
                .collect();
            let conds = conditions.iter()
                .map(|o| self.intern_condition(py, o))
                .collect::<PyResult<Vec<_>>>()?;
            return Ok(Condition::and(conds));
        }

        if let Ok(c) = obj.downcast::<OrCondition>() {
            let conditions: Vec<PyObject> = c.borrow().conditions.iter()
                .map(|o| o.clone_ref(py))
                .collect();
            let conds = conditions.iter()
                .map(|o| self.intern_condition(py, o))
                .collect::<PyResult<Vec<_>>>()?;
            return Ok(Condition::or(conds));
        }

        if let Ok(c) = obj.downcast::<NotCondition>() {
            let inner_obj = c.borrow().condition.clone_ref(py);
            let inner = self.intern_condition(py, &inner_obj)?;
            return Ok(Condition::not(inner));
        }

        Err(PyErr::new::<pyo3::exceptions::PyTypeError, _>(
            format!("unknown condition type: {}", obj.get_type().name()?)
        ))
    }
}

// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
// RuleChecker
// ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

#[derive(Clone, Copy)]
struct Cursor {
    start: Option<usize>,
    end: usize,
}

#[pyclass]
pub struct RuleChecker {
    nodes: Vec<RuleNode>,
    transitions: Vec<Transition>,
    tables: Vec<TransitionTable>,
    optional_closure: Vec<Vec<usize>>,
    eof_closure: Vec<Vec<usize>>,
    bos_epsilon: Vec<usize>,
    form_dict: FxHashMap<String, u32>,
    lemma_dict: FxHashMap<String, u16>,
    english_batchim: FxHashMap<String, u8>,
}

#[pymethods]
impl RuleChecker {
    fn _token_batchims(&self, tokens: &Bound<'_, PyList>) -> PyResult<Vec<u8>> {
        Ok(self.enrich_tokens(tokens)?.iter().map(|token| token.batchim).collect())
    }

    fn _tuple_batchims(&self, tokens: Vec<(String, String, u32, u32, u16, String)>) -> Vec<u8> {
        self.enrich_from_tuples(&tokens).iter().map(|token| token.batchim).collect()
    }

    pub fn check(&self, py: Python, tokens: &Bound<'_, PyList>) -> PyResult<Vec<(u32, u32, u32)>> {
        let enriched = self.enrich_tokens(tokens)?;
        let errors = py.allow_threads(|| self.check_inner(&enriched));
        Ok(errors.into_iter().map(Into::into).collect())
    }

    pub fn check_batch(&self, py: Python, batch: Vec<Bound<'_, PyList>>) -> PyResult<Vec<Vec<(u32, u32, u32)>>> {
        let enriched_batch: PyResult<Vec<_>> = batch.iter()
            .map(|tokens| self.enrich_tokens(tokens))
            .collect();
        let enriched_batch = enriched_batch?;

        Ok(py.allow_threads(|| {
            enriched_batch.par_iter()
                .map(|enriched| {
                    self.check_inner(enriched)
                        .into_iter()
                        .map(Into::into)
                        .collect()
                })
                .collect()
        }))
    }

    pub fn check_batch_tuples(
        &self,
        py: Python,
        batch: Vec<Vec<(String, String, u32, u32, u16, String)>>,
    ) -> PyResult<Vec<Vec<(u32, u32, u32)>>> {
        let enriched_batch: Vec<Vec<EnrichedToken>> = batch.iter()
            .map(|tokens| self.enrich_from_tuples(tokens))
            .collect();

        Ok(py.allow_threads(|| {
            enriched_batch.par_iter()
                .map(|enriched| {
                    self.check_inner(enriched)
                        .into_iter()
                        .map(Into::into)
                        .collect()
                })
                .collect()
        }))
    }

    /// Diagnostic snapshot. Graph estimate covers arena capacities and table-owned heap
    /// buffers only, excluding closures, dictionaries, Condition-owned allocations,
    /// Python objects, allocator overhead and hash control bytes; it is not RSS.
    pub fn stats(&self) -> RuleCheckerStats {
        use std::mem::size_of;
        let mut root_counts = [0; 6];
        match self.nodes[ROOT].outgoing {
            Outgoing::Empty => {}
            Outgoing::One(ti) => {
                let bucket = match self.transitions[ti].condition {
                    Condition::Tag(_) => 0,
                    Condition::Form(_) => 1,
                    Condition::FormTag(_) => 2,
                    Condition::Batchim(_) => 3,
                    Condition::AnyBatchim => 4,
                    _ => 5,
                };
                root_counts[bucket] = 1;
            }
            Outgoing::Many(table_idx) => {
                let table = &self.tables[table_idx];
                // First four fields count occupied keys/slots, last two count transitions.
                root_counts = [table.tag_transitions.len(), table.form_transitions.len(),
                    table.form_and_tag_transitions.len(),
                    table.batchim_transitions.as_deref().map_or(0, |arr| arr.iter().flatten().count()),
                    table.any_batchim_transitions.len(), table.fallback_transitions.len()];
            }
        }
        let mut distribution = [0; 3];
        for node in &self.nodes {
            distribution[match node.outgoing {
                Outgoing::Empty => 0, Outgoing::One(_) => 1, Outgoing::Many(_) => 2,
            }] += 1;
        }
        let node_arena_bytes = self.nodes.capacity() * size_of::<RuleNode>();
        let transition_arena_bytes = self.transitions.capacity() * size_of::<Transition>();
        let table_arena_bytes = self.tables.capacity() * size_of::<TransitionTable>();
        let estimated_table_heap_bytes = self.tables.iter().map(TransitionTable::estimated_heap_bytes).sum::<usize>();
        RuleCheckerStats {
            total_nodes: self.nodes.len(),
            total_transitions: self.transitions.len(),
            root_tag_transitions: root_counts[0],
            root_form_transitions: root_counts[1],
            root_form_and_tag_transitions: root_counts[2],
            root_batchim_transitions: root_counts[3],
            root_any_batchim_transitions: root_counts[4],
            root_fallback_transitions: root_counts[5],
            empty_nodes: distribution[0], one_nodes: distribution[1], many_nodes: distribution[2],
            transition_table_count: self.tables.len(),
            node_arena_bytes, transition_arena_bytes, table_arena_bytes, estimated_table_heap_bytes,
            estimated_graph_bytes: node_arena_bytes + transition_arena_bytes + table_arena_bytes + estimated_table_heap_bytes,
        }
    }
}

impl RuleChecker {
    fn enrich_from_tuples(&self, tokens: &[(String, String, u32, u32, u16, String)]) -> Vec<EnrichedToken> {
        tokens.iter().map(|(form, tag, start, end, len, lemma)| {
            let form_idx  = self.form_dict.get(form.as_str()).copied().unwrap_or(0);
            let tag_idx   = TAG2IDX.get(tag.as_str()).copied().unwrap_or(0);
            let lemma_idx = self.lemma_dict.get(lemma.as_str()).copied().unwrap_or(0);
            let batchim   = self.batchim_for_token(form);
            EnrichedToken::new(form_idx, tag_idx, *start, *end, lemma_idx, *len, batchim)
        }).collect()
    }

    fn enrich_tokens(&self, tokens: &Bound<'_, PyList>) -> PyResult<Vec<EnrichedToken>> {
        tokens.iter()
            .map(|t| {
                let form:  String = t.getattr("form")?.extract()?;
                let tag:   String = t.getattr("tag")?.extract()?;
                let start: u32    = t.getattr("start")?.extract()?;
                let end:   u32    = t.getattr("end")?.extract()?;
                let len:   u16    = t.getattr("len")?.extract()?;
                let lemma: String = t.getattr("lemma")?.extract()?;

                let form_idx  = self.form_dict.get(&form).copied().unwrap_or(0);
                let tag_idx   = TAG2IDX.get(tag.as_str()).copied().unwrap_or(0);
                let lemma_idx = self.lemma_dict.get(&lemma).copied().unwrap_or(0);
                let batchim   = self.batchim_for_token(&form);

                Ok(EnrichedToken::new(form_idx, tag_idx, start, end, lemma_idx, len, batchim))
            })
            .collect()
    }

    fn batchim_for_token(&self, form: &str) -> u8 {
        let batchim = Self::get_hangul_batchim(form);
        if batchim > 0 {
            return batchim;
        }
        self.english_batchim.get(&form.to_ascii_lowercase()).copied().unwrap_or(0)
    }

    fn get_hangul_batchim(form: &str) -> u8 {
        let Some(last) = form.chars().last() else { return 0; };
        let code = last as u32;
        if !(0xAC00..=0xD7A3).contains(&code) {
            return 0;
        }
        ((code - 0xAC00) % 28 + 1) as u8
    }

    fn check_inner(&self, tokens: &[EnrichedToken]) -> Vec<RuleError> {
        // NFA 시뮬레이션 기반 토큰 검사.

        // 각 토큰마다 아래 4단계를 반복:
        // 1) root에서 새 커서 시작
        // 2) optional 전이로 도달 가능한 노드 확장 (epsilon closure, 사전 계산된 vec 사용)
        //    token_idx == 0이면 BOS epsilon 사용 (NOT + context인 조건을 엡실론 전이)
        // 3) 출력 가능한 노드에서 에러 수집
        // 4) 현재 토큰과 매칭되는 전이를 따라 커서 전진

        // 동일 노드에 여러 커서가 도달하면 가장 늦은 시작점만 유지 (최단 매치 우선).
        // 루프 종료 후 남은 커서에 대해 EOF closure로 확장해 출력 수집.

        #[derive(PartialEq)]
        enum SpacingState { Bos, Spaced, Attached, Overlapped }
        if tokens.is_empty() { return Vec::new(); }

        let mut errors: Vec<RuleError> = Vec::new();
        let mut active_cursors:   FxHashMap<usize, Cursor> = FxHashMap::default();
        let mut next_cursors:     FxHashMap<usize, Cursor> = FxHashMap::default();
        let mut expanded_cursors: FxHashMap<usize, Cursor> = FxHashMap::default();
        let mut candidates: Vec<usize> = Vec::new();
        let mut yielded_outputs: FxHashSet<(usize, usize)> = FxHashSet::default();

        for (token_idx, token) in tokens.iter().enumerate() {
            let spacing_state = if token_idx == 0 {
                SpacingState::Bos
            } else {
                let prev = &tokens[token_idx - 1];
                match token.start.cmp(&prev.end) {
                    Ordering::Greater => SpacingState::Spaced,
                    Ordering::Equal   => SpacingState::Attached,
                    Ordering::Less    => SpacingState::Overlapped,
                }
            };

            expanded_cursors.clear();

            // ── Phase 1: epsilon closure ──
            if token_idx == 0 {
                for &node_idx in &self.bos_epsilon {
                    expanded_cursors.insert(node_idx, Cursor { start: None, end: 0 });
                }
            }

            active_cursors.insert(ROOT, Cursor { start: None, end: token_idx });
            Self::expand_cursors(&active_cursors, &self.optional_closure, &mut expanded_cursors);

            // ── Phase 2: 출력 수집 & 전이 탐색 ──
            next_cursors.clear();
            let mut current_step_errors: FxHashMap<(usize, usize), RuleError> = FxHashMap::default();

            for (&node_idx, &cursor) in &expanded_cursors {
                let node = &self.nodes[node_idx];

                // 2-A: 출력 수집
                if let Some(start_token_idx) = cursor.start {
                    if start_token_idx < token_idx && !yielded_outputs.contains(&(node_idx, start_token_idx)) {
                        yielded_outputs.insert((node_idx, start_token_idx));
                        Self::collect_error(node, node_idx, start_token_idx, cursor.end, &mut current_step_errors);
                    }
                }

                // One uses direct condition evaluation, without an index or candidate buffer.
                let matching: &[usize] = match &node.outgoing {
                    Outgoing::Empty => continue,
                    Outgoing::One(ti) => {
                        if !self.transitions[*ti].condition.check_match(token) { continue; }
                        std::slice::from_ref(ti)
                    }
                    Outgoing::Many(table_idx) => {
                        let table = &self.tables[*table_idx];
                        candidates.clear();
                        if let Some(trans_indices) = table.tag_transitions.get(&token.tag()) {
                            candidates.extend_from_slice(trans_indices);
                        }
                        if token.form() > 0 {
                            if let Some(trans_indices) = table.form_transitions.get(&token.form()) {
                                candidates.extend_from_slice(trans_indices);
                            }
                            if let Some(trans_indices) = table.form_and_tag_transitions.get(&token.form_tag) {
                                candidates.extend_from_slice(trans_indices);
                            }
                        }
                        if token.batchim > 0 {
                            if let Some(arr) = &table.batchim_transitions {
                                if let Some(trans_indices) = &arr[token.batchim as usize] {
                                    candidates.extend_from_slice(trans_indices);
                                }
                            }
                            if token.batchim > 1 {
                                candidates.extend_from_slice(&table.any_batchim_transitions);
                            }
                        }

                        for &trans_idx in &table.fallback_transitions {
                            let trans = &self.transitions[trans_idx];
                            if trans.condition.check_match(token) {
                                candidates.push(trans_idx);
                            }
                        }

                        &candidates
                    }
                };

                // 2-C: spacing 필터 + next_cursors 업데이트
                for &trans_idx in matching {
                    let trans = &self.transitions[trans_idx];

                    match (&trans.spacing_rule, &spacing_state) {
                        (SpacingRule::ANY, _) => {}
                        (SpacingRule::SPACED, SpacingState::Spaced) => {}
                        (SpacingRule::ATTACHED, SpacingState::Attached) => {}
                        (SpacingRule::OVERLAPPED, SpacingState::Overlapped) => {}
                        _ => continue,
                    }

                    let target    = trans.target_node;
                    let new_start = if cursor.start.is_none() && !trans.is_context { Some(token_idx) } else { cursor.start };
                    let new_end   = if !trans.is_context { token_idx } else { cursor.end };

                    let entry = next_cursors.entry(target).or_insert(Cursor { start: new_start, end: new_end });
                    if Self::is_later_start(new_start, entry.start) {
                        *entry = Cursor { start: new_start, end: new_end };
                    }
                }
            }

            // ── Phase 3: 에러 수집 & 커서 스왑 ──
            for (_, err) in current_step_errors {
                errors.push(err);
            }
            std::mem::swap(&mut active_cursors, &mut next_cursors);
        }

        // ── EOF epsilon ──
        let mut final_expanded: FxHashMap<usize, Cursor> = FxHashMap::default();
        Self::expand_cursors(&active_cursors, &self.eof_closure, &mut final_expanded);

        let mut final_step_errors: FxHashMap<(usize, usize), RuleError> = FxHashMap::default();
        for (node_idx, cursor) in final_expanded {
            let Some(start_token_idx) = cursor.start else { continue; };
            if yielded_outputs.contains(&(node_idx, start_token_idx)) { continue; }
            let node = &self.nodes[node_idx];
            Self::collect_error(node, node_idx, start_token_idx, cursor.end, &mut final_step_errors);
        }

        for (_, err) in final_step_errors {
            errors.push(err);
        }

        errors
    }

    fn is_later_start(new: Option<usize>, old: Option<usize>) -> bool {
        match (new, old) {
            (None, _)           => false,
            (Some(_), None)     => true,
            (Some(a), Some(b))  => a > b,
        }
    }

    // 더 짧은 것 선택, 길이 같으면 더 뒤에 있는 것
    fn update_shortest_match(
        storage: &mut FxHashMap<(usize, usize), RuleError>,
        node_idx: usize,
        start_token_idx: usize,
        entry: RuleError,
    ) {
        let key = (node_idx, start_token_idx);
        match storage.get(&key) {
            None => { storage.insert(key, entry); }
            Some(existing) => {
                let old_len = existing.end_token_idx - existing.start_token_idx;
                let new_len = entry.end_token_idx - entry.start_token_idx;
                if new_len < old_len || (new_len == old_len && entry.start_token_idx > existing.start_token_idx) {
                    storage.insert(key, entry);
                }
            }
        }
    }

    fn collect_error(
        node: &RuleNode,
        node_idx: usize,
        start_token_idx: usize,
        end_idx: usize,
        storage: &mut FxHashMap<(usize, usize), RuleError>,
    ) {
        let Some(match_id) = node.match_id else { return; };
        let entry = RuleError {
            match_id,
            start_token_idx: start_token_idx as u32,
            end_token_idx: end_idx as u32,
        };
        Self::update_shortest_match(storage, node_idx, start_token_idx, entry);
    }

    fn expand_cursors(
        source: &FxHashMap<usize, Cursor>,
        closure: &[Vec<usize>],
        target: &mut FxHashMap<usize, Cursor>,
    ) {
        for (&node_idx, &cursor) in source {
            for &closure_node in &closure[node_idx] {
                let entry = target.entry(closure_node).or_insert(cursor);
                if Self::is_later_start(cursor.start, entry.start) {
                    *entry = cursor;
                }
            }
        }
    }
}

#[pyclass]
#[derive(Clone)]
pub struct RuleCheckerStats {
    #[pyo3(get)] pub empty_nodes: usize,
    #[pyo3(get)] pub one_nodes: usize,
    #[pyo3(get)] pub many_nodes: usize,
    #[pyo3(get)] pub transition_table_count: usize,
    #[pyo3(get)] pub node_arena_bytes: usize,
    #[pyo3(get)] pub transition_arena_bytes: usize,
    #[pyo3(get)] pub table_arena_bytes: usize,
    #[pyo3(get)] pub estimated_table_heap_bytes: usize,
    #[pyo3(get)] pub estimated_graph_bytes: usize,
    #[pyo3(get)] pub total_nodes: usize,
    #[pyo3(get)] pub total_transitions: usize,
    #[pyo3(get)] pub root_tag_transitions: usize,
    #[pyo3(get)] pub root_form_transitions: usize,
    #[pyo3(get)] pub root_form_and_tag_transitions: usize,
    #[pyo3(get)] pub root_batchim_transitions: usize,
    #[pyo3(get)] pub root_any_batchim_transitions: usize,
    #[pyo3(get)] pub root_fallback_transitions: usize,
}

#[pymethods]
impl RuleCheckerStats {
    fn __repr__(&self) -> String {
        format!(
            "RuleCheckerStats(nodes={}, transitions={}, empty={}, one={}, many={}, tables={}, estimated_graph_bytes={}, root[tag={}, form={}, tag+form={}, batchim={}, any_batchim={}, fallback={}])",
            self.total_nodes, self.total_transitions,
            self.empty_nodes, self.one_nodes, self.many_nodes, self.transition_table_count, self.estimated_graph_bytes,
            self.root_tag_transitions, self.root_form_transitions,
            self.root_form_and_tag_transitions, self.root_batchim_transitions,
            self.root_any_batchim_transitions, self.root_fallback_transitions,
        )
    }
}

#[cfg(test)]
mod storage_tests {
    use super::*;
    use std::mem::size_of;

    #[test]
    fn reuse_promotion_and_all_transition_identity_fields() {
        let mut b = RuleCheckerBuilder::new();
        let a = b.get_or_create_next_node(ROOT, Condition::Tag(1), SpacingRule::ANY, false, false);
        assert_eq!(a, b.get_or_create_next_node(ROOT, Condition::Tag(1), SpacingRule::ANY, false, false));
        assert!(matches!(b.nodes[ROOT].outgoing, Outgoing::One(0)));
        assert!(b.tables.is_empty());
        b.get_or_create_next_node(ROOT, Condition::Tag(2), SpacingRule::ANY, false, false);
        b.get_or_create_next_node(ROOT, Condition::Tag(1), SpacingRule::SPACED, false, false);
        b.get_or_create_next_node(ROOT, Condition::Tag(1), SpacingRule::ANY, true, false);
        b.get_or_create_next_node(ROOT, Condition::Tag(1), SpacingRule::ANY, false, true);
        assert_eq!(a, b.get_or_create_next_node(ROOT, Condition::Tag(1), SpacingRule::ANY, false, false));
        assert_eq!(b.tables.len(), 1);
        let mut indices: Vec<_> = b.nodes[ROOT].iter_all_transitions(&b.tables).copied().collect();
        indices.sort_unstable();
        assert_eq!(indices, vec![0, 1, 2, 3, 4]);
        let c = b.build();
        assert!(b.nodes.is_empty() && b.transitions.is_empty() && b.tables.is_empty());
        assert_eq!(c.tables.len(), 1);
        assert_eq!(c.stats().root_tag_transitions, 2); // keys, not five transitions
    }

    #[test]
    fn table_heap_counts_capacity_and_box_slots_without_duplicate_headers() {
        let mut table = TransitionTable::new();
        assert_eq!(table.estimated_heap_bytes(), 0);
        table.tag_transitions.insert(1, Vec::with_capacity(11));
        table.form_transitions.insert(2, Vec::with_capacity(13));
        table.form_and_tag_transitions.insert(3, Vec::with_capacity(17));
        table.batchim_transitions = Some(Box::new(std::array::from_fn(|_| None)));
        table.batchim_transitions.as_mut().unwrap()[28] = Some(Vec::with_capacity(19));
        table.any_batchim_transitions.reserve_exact(23);
        table.fallback_transitions.reserve_exact(29);
        // All buffers have len=0: a length-based estimate would miss them.
        let entries = table.tag_transitions.capacity() * size_of::<(u8, Vec<usize>)>()
            + (table.form_transitions.capacity() + table.form_and_tag_transitions.capacity())
                * size_of::<(u32, Vec<usize>)>();
        assert_eq!(table.estimated_heap_bytes(), entries
            + size_of::<[Option<Vec<usize>>; 29]>()
            + (11 + 13 + 17 + 19 + 23 + 29) * size_of::<usize>());
    }

    #[test]
    fn graph_arenas_use_reserved_capacity() {
        let mut b = RuleCheckerBuilder::new();
        b.get_or_create_next_node(ROOT, Condition::Tag(1), SpacingRule::ANY, false, false);
        let mut c = b.build();
        c.nodes.reserve_exact(10);
        c.transitions.reserve_exact(20);
        c.tables.reserve_exact(3);
        let stats = c.stats();
        assert_eq!(stats.node_arena_bytes, c.nodes.capacity() * size_of::<RuleNode>());
        assert_eq!(stats.transition_arena_bytes, c.transitions.capacity() * size_of::<Transition>());
        assert_eq!(stats.table_arena_bytes, c.tables.capacity() * size_of::<TransitionTable>());
        assert_eq!(stats.estimated_table_heap_bytes, 0);
        assert_eq!(stats.estimated_graph_bytes,
            stats.node_arena_bytes + stats.transition_arena_bytes + stats.table_arena_bytes);
        assert_eq!(stats.empty_nodes + stats.one_nodes + stats.many_nodes, stats.total_nodes);
        assert_eq!(stats.transition_table_count, stats.many_nodes);
    }
}
