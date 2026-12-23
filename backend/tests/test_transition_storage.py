"""Storage regressions exercise raw Rust matches before Python postprocessing."""
from types import SimpleNamespace

import pytest
import _core as core

from src.engines.spell_checker import SpellChecker
from src.engines.configs.rule_builder import RuleBuilder
from src.models.interface import SpellErrorType


def step(condition, spacing=0, optional=False, context=False):
    return condition, spacing, optional, context


def tokens(*forms):
    return [SimpleNamespace(form=form, tag="NNG", start=i * 2, end=i * 2 + 1,
                            len=1, lemma="lemma") for i, form in enumerate(forms)]


def build(paths, siblings=False):
    b = core.RuleCheckerBuilder()
    for match_id, path in enumerate(paths, 1):
        b.add_rule(path, match_id)
        if siblings:
            # Promote every node on the tested path, including internal nodes.
            for i in range(len(path)):
                b.add_rule(path[:i] + [step(core.FormCondition("__nonmatching_sibling__"))], 999)
    return b.build()


def raw(checker, batch):
    expected = [sorted(checker.check(ts)) for ts in batch]
    assert [sorted(x) for x in checker.check_batch(batch)] == expected
    tuples = [[(t.form, t.tag, t.start, t.end, t.len, t.lemma) for t in ts] for ts in batch]
    assert [sorted(x) for x in checker.check_batch_tuples(tuples)] == expected
    return expected


def assert_stats(s):
    assert s.empty_nodes + s.one_nodes + s.many_nodes == s.total_nodes
    assert s.transition_table_count == s.many_nodes
    assert s.estimated_graph_bytes == (s.node_arena_bytes + s.transition_arena_bytes
                                      + s.table_arena_bytes + s.estimated_table_heap_bytes)


def test_empty_and_one_root_and_readonly_stats():
    c = build([])
    s = c.stats()
    assert_stats(s)
    assert (s.total_nodes, s.empty_nodes, s.one_nodes, s.many_nodes) == (1, 1, 0, 0)
    assert s.table_arena_bytes == s.estimated_table_heap_bytes == 0
    assert s.root_tag_transitions == s.root_fallback_transitions == 0
    assert raw(c, [[], tokens("A")]) == [[], []]
    c = build([[step(core.FormCondition("A"))]])
    s = c.stats()
    assert_stats(s)
    assert (s.empty_nodes, s.one_nodes, s.many_nodes, s.root_form_transitions) == (1, 1, 0, 1)
    assert s.table_arena_bytes == s.estimated_table_heap_bytes == 0
    # Leaf output is collected both at EOF and before the next token.
    assert raw(c, [tokens("A"), tokens("A", "X"), tokens("X")]) == [[(1, 0, 0)], [(1, 0, 0)], []]
    with pytest.raises(AttributeError):
        s.one_nodes = 4
    assert "one=1" in repr(s) and "estimated_graph_bytes=" in repr(s)


def test_prefix_duplicate_and_second_unique_transition():
    a, b, c = [step(core.FormCondition(x)) for x in "ABC"]
    builder = core.RuleCheckerBuilder()
    builder.add_rule([a, b], 1)
    builder.add_rule([a, b], 1)
    builder.add_rule([a, b, c], 2)
    checker = builder.build()
    s = checker.stats()
    assert_stats(s)
    assert (s.total_nodes, s.total_transitions, s.one_nodes, s.many_nodes) == (4, 3, 3, 0)
    assert raw(checker, [tokens("A", "B"), tokens("A", "B", "C")]) == [
        [(1, 0, 1)], [(1, 0, 1), (2, 0, 2)]]
    checker = build([[a, b], [a, step(core.FormCondition("D"))]])
    s = checker.stats()
    assert_stats(s)
    assert (s.one_nodes, s.many_nodes, s.transition_table_count) == (1, 1, 1)
    assert raw(checker, [tokens("A", "B"), tokens("A", "D")]) == [[(1, 0, 1)], [(2, 0, 1)]]


@pytest.mark.parametrize("condition,forms,expected", [
    (core.TagCondition("NNG"), ["unknown"], True),
    (core.FormCondition("A"), ["A"], True),
    (core.FormCondition("A"), ["unregistered"], False),
    (core.TagAndFormCondition("A", "NNG"), ["A"], True),
    (core.TagAndFormCondition("A", "NNG"), ["unregistered"], False),
    (core.TagAndFormCondition("A", "VV"), ["A"], False),
    (core.BatchimCondition(""), ["가"], True),
    (core.BatchimCondition(""), ["A"], False),
    (core.BatchimCondition("ᇂ"), ["힣"], True),
    (core.AnyBatchimCondition(), ["A"], False),
    (core.AnyBatchimCondition(), ["가"], False),
    (core.AnyBatchimCondition(), ["각"], True),
    (core.AnyBatchimCondition(), ["힣"], True),
    (core.AnyCondition(), ["A"], True),
    (core.LengthCondition(1), ["A"], True),
    (core.LengthLongerCondition(2), ["A"], False),
    (core.FirstTokenCondition(), ["A"], True),
    (core.LemmaCondition("lemma"), ["A"], True),
    (core.TagSetCondition(["NNG", "VV"]), ["A"], True),
    (core.FormSetCondition(["A", "B"]), ["A"], True),
    (core.FormSetCondition(["A", "B"]), ["unregistered"], False),
    (core.AndCondition([core.TagCondition("NNG"), core.FormCondition("A")]), ["A"], True),
    (core.OrCondition([core.FormCondition("A"), core.FormCondition("B")]), ["B"], True),
    (core.NotCondition(core.FormCondition("B")), ["A"], True),
])
def test_one_many_condition_equivalence(condition, forms, expected):
    paths = [[step(condition)]]
    one, many = build(paths), build(paths, siblings=True)
    assert one.stats().one_nodes == many.stats().many_nodes == 1
    actual = raw(one, [tokens(*forms)])
    assert actual == raw(many, [tokens(*forms)])
    assert bool(actual[0]) is expected


@pytest.mark.parametrize("spacing,start,end,matched", [
    (0, 3, 4, True), (1, 3, 4, True), (1, 2, 3, False),
    (2, 2, 3, True), (2, 3, 4, False), (3, 1, 3, True), (3, 2, 3, False),
])
@pytest.mark.parametrize("context", [False, True])
def test_one_many_spacing_context(spacing, start, end, matched, context):
    path = [step(core.FormCondition("A")), step(core.FormCondition("B"), spacing, context=context)]
    ts = tokens("A", "B"); ts[0].end = 2; ts[1].start = start; ts[1].end = end
    actual = raw(build([path]), [ts])
    assert actual == raw(build([path], siblings=True), [ts])
    assert actual == ([[(1, 0, 0 if context else 1)]] if matched else [[]])


@pytest.mark.parametrize("path,forms,expected", [
    ([step(core.FormCondition("A")), step(core.FormCondition("B"), optional=True)], ["A"], [(1, 0, 0)]),
    ([step(core.FormCondition("A"), optional=True), step(core.FormCondition("B"))], ["B"], [(1, 0, 0)]),
    ([step(core.NotCondition(core.FormCondition("X")), context=True), step(core.FormCondition("A"))], ["A"], [(1, 0, 0)]),
    ([step(core.FormCondition("A")), step(core.NotCondition(core.FormCondition("X")), context=True)], ["A"], [(1, 0, 0)]),
    ([step(core.FormCondition("A")), step(core.NotCondition(core.FormCondition("X")), context=True)], ["A", "X"], []),
    ([step(core.FormCondition("A"), context=True), step(core.FormCondition("B"))], ["A", "B"], [(1, 1, 1)]),
])
def test_one_many_optional_bos_eof_context(path, forms, expected):
    actual = raw(build([path]), [tokens(*forms)])
    assert actual == [expected]
    assert actual == raw(build([path], siblings=True), [tokens(*forms)])


def test_tag_and_formtag_both_survive_and_bucket_counts():
    c = build([[step(core.TagCondition("NNG"))], [step(core.TagAndFormCondition("A", "NNG"))]])
    assert raw(c, [tokens("A")]) == [[(1, 0, 0), (2, 0, 0)]]
    s = c.stats()
    assert (s.root_tag_transitions, s.root_form_and_tag_transitions) == (1, 1)
    # Multiple transitions in a single indexed bucket still count as one key.
    c = build([[step(core.TagCondition("NNG"))], [step(core.TagCondition("NNG"), optional=True)]])
    assert c.stats().total_transitions == 2 and c.stats().root_tag_transitions == 1


def test_wrapper_stats_lazy_build():
    c = SpellChecker()
    rules = RuleBuilder(SpellErrorType.TEST).form("A").msg("test").build()
    c.add_rule_from_list(rules)
    assert isinstance(c.stats(), core.RuleCheckerStats)
    assert c.stats().one_nodes == 1
    assert c.stats().estimated_graph_bytes > 0
    assert_stats(c.stats())
    with pytest.raises(RuntimeError):
        c.add_rule_from_list(rules)


@pytest.mark.parametrize("condition,field", [
    (core.TagCondition("NNG"), "root_tag_transitions"),
    (core.FormCondition("A"), "root_form_transitions"),
    (core.TagAndFormCondition("A", "NNG"), "root_form_and_tag_transitions"),
    (core.BatchimCondition(""), "root_batchim_transitions"),
    (core.AnyBatchimCondition(), "root_any_batchim_transitions"),
    (core.LengthCondition(1), "root_fallback_transitions"),
])
def test_one_root_bucket_stats_without_allocating_table(condition, field):
    s = build([[step(condition)]]).stats()
    fields = ["root_tag_transitions", "root_form_transitions", "root_form_and_tag_transitions",
              "root_batchim_transitions", "root_any_batchim_transitions", "root_fallback_transitions"]
    assert {f: getattr(s, f) for f in fields} == {f: int(f == field) for f in fields}
    assert s.transition_table_count == s.table_arena_bytes == s.estimated_table_heap_bytes == 0


@pytest.mark.parametrize("spacing", [1, 2, 3])
def test_one_many_bos_spacing_rejected(spacing):
    path = [step(core.FormCondition("A"), spacing)]
    assert raw(build([path]), [tokens("A")]) == [[]]
    assert raw(build([path], siblings=True), [tokens("A")]) == [[]]
