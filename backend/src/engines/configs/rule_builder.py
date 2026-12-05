from typing import TypeAlias, Callable
from itertools import product
from dataclasses import dataclass
import warnings

from src.models.spell_checker_classes import *
from src.models.interface import SpellErrorType, Tag, RuleId, DetailedMessage, SPELL_ERROR_TYPE_PRIORITY
from src.engines.configs.rule_builder_parser import MessageTokenizer, MessageParser, TagNode, TextNode, MethodNode, QuotedNode, MESSAGE_METHODS
from src.utils.hangul import number_last_char

ErrorMessage: TypeAlias = str
RuleSteps: TypeAlias = list[tuple[Condition, SpacingRule, bool, bool]]
Priority: TypeAlias = int
KoSpellRules: TypeAlias = tuple[RuleSteps, "CompiledMessage", SpellErrorType, RuleId, DetailedMessage, Priority]
AndParam: TypeAlias = "Condition | _TagSet | _FormSet"
MessagePart: TypeAlias = str | Callable[[list], str]

tokenizer = MessageTokenizer()
parser = MessageParser()

class _DynamicPart:
    __slots__ = ('_fn', '_desc')

    def __init__(self, fn: Callable[[list], str], desc: str):
        self._fn = fn
        self._desc = desc

    def __call__(self, tokens: list) -> str:
        return self._fn(tokens)

    def __repr__(self) -> str:
        return f"<{self._desc}>"

class CompiledMessage:
    def __init__(self, parts: list[MessagePart]):
        self._parts = parts

    def __repr__(self) -> str:
        parts_repr = ", ".join(repr(p) for p in self._parts)
        return f"CompiledMessage([{parts_repr}])"

    def render(self, tokens: list) -> str:
        return "".join(
            part if isinstance(part, str) else part(tokens)
            for part in self._parts
        )

def _last_hangul(s: str) -> str:
    for ch in reversed(s):
        if "가" <= ch <= "힣":
            return ch

    try:
        return number_last_char(s)
    except ValueError:
        pass

    return ""

def _select_josa(a: str, b: str, last_char: str) -> str:
    """
    받침 여부에 따라 a(받침 있음) / b(받침 없음) 선택.
    으로/로 계열: ㄹ받침이면 b로.
    """
    if not ('가' <= last_char <= '힣'):
        return b
    code = (ord(last_char) - 0xAC00) % 28
    if code == 0:
        return b
    if code == 8 and a.startswith("으") and b == a[1:]:  # ㄹ받침 + 으로/로 계열
        return b
    return a

def _merge_strings(parts: list[MessagePart]) -> list[MessagePart]:
    merged: list[MessagePart] = []
    for part in parts:
        if merged and isinstance(merged[-1], str) and isinstance(part, str):
            merged[-1] += part
        else:
            merged.append(part)
    return merged

def _iter_forms(cond) -> list[str]:
    if isinstance(cond, (TagAndFormCondition, FormCondition)):
        return [cond.form]
    if isinstance(cond, AndCondition):
        out = []
        for c in cond.conditions:
            out.extend(_iter_forms(c))
        return out
    return []  # OrCondition/NotCondition 등은 form을 확정할 수 없으므로 제외

def _step_form_count(step) -> int:
    per_branch = [len(_iter_forms(c)) for c in step.conditions]
    # 모든 OR 분기가 form을 만들 때만 "보장"으로 인정
    return min(per_branch) if per_branch and all(n >= 1 for n in per_branch) else 0

def compile_message(parsed_msg: list, combo: tuple[Condition, ...], source: str = "") -> CompiledMessage:
    form_vals = [f for c in combo for f in _iter_forms(c)]

    result: list[MessagePart] = []
    for node in parsed_msg:
        match node:
            case TextNode():
                result.append(node.value)
            case TagNode(name="form", index=i):
                if i >= len(form_vals):
                    msg = (
                        f"{{form[{i}]}} is out of range: "
                        f"only {len(form_vals)} form condition(s) exist (indices 0–{len(form_vals)-1})"
                    )
                    if source:
                        msg += f"\n  in: {source}"
                    raise IndexError(msg)
                result.append(form_vals[i])
            case TagNode(name="dform", index=i):
                result.append(_DynamicPart(lambda tokens, i=i: tokens[i].form, f"dform[{i}]"))
            case TagNode(name="dtag", index=i):
                result.append(_DynamicPart(lambda tokens, i=i: tokens[i].tag, f"dtag[{i}]"))
            case QuotedNode():
                result.append(node.value)
            case MethodNode():
                result.append(_compile_method(node, form_vals, result, source))

    return CompiledMessage(_merge_strings(result))

def _compile_method(node: MethodNode, form_vals: list[str], result: list[MessagePart], source: str = "") -> MessagePart:
    if node.name == "batchim":
        return _compile_batchim(node, form_vals, result, source)

    method_spec = MESSAGE_METHODS[node.name]
    compiled_args = [
        tuple(_compile_tuple_item(item, form_vals) for item in arg.items)
        for arg in node.args
    ]

    method_spec.validate_func(node.args)

    if any(callable(part) for arg in compiled_args for part in arg):
        def dynamic(tokens, args=compiled_args, fn=method_spec.func):
            resolved = [
                tuple(p if isinstance(p, str) else p(tokens) for p in arg)
                for arg in args
            ]
            return fn(resolved)
        desc_args = ", ".join(
            "(" + ", ".join(repr(p) for p in arg) + ")"
            for arg in compiled_args
        )
        return _DynamicPart(dynamic, f"{node.name}({desc_args})")

    return method_spec.func(compiled_args)  # type: ignore[misc]

def _compile_batchim(node: MethodNode, form_vals: list[str], result: list[MessagePart], source: str = "") -> MessagePart:
    if not result:
        msg = "batchim() requires a preceding expression in the message"
        if source:
            msg += f"\n  in: {source}"
        raise ValueError(msg)

    MESSAGE_METHODS["batchim"].validate_func(node.args)

    a: str = node.args[0].items[0].value  # 받침 있음 (e.g. "으로")
    b: str = node.args[0].items[1].value  # 받침 없음 (e.g. "로")

    # 역방향으로 스캔: 한글 없는 정적 파트는 건너뜀, 동적 파트를 만나면 런타임으로 전환
    for part in reversed(result):
        if isinstance(part, str):
            ch = _last_hangul(part)
            if ch:
                return _select_josa(a, b, ch)
        else:  # _DynamicPart — 런타임에 스캔
            preceding = list(result)
            def dynamic(tokens, a=a, b=b, parts=preceding):
                for p in reversed(parts):
                    if isinstance(p, str):
                        ch = _last_hangul(p)
                        if ch:
                            return _select_josa(a, b, ch)
                    else:
                        ch = _last_hangul(p(tokens))
                        if ch:
                            return _select_josa(a, b, ch)
                return _select_josa(a, b, "")
            return _DynamicPart(dynamic, f"batchim({a!r},{b!r})")

    return _select_josa(a, b, "")

def _compile_tuple_item(item, form_vals: list[str]) -> MessagePart:
    match item:
        case QuotedNode():
            try:
                return Tag[item.value].value
            except KeyError:
                return item.value
        case TagNode(name="form", index=i):
            return form_vals[i]
        case TagNode(name="dform", index=i):
            return _DynamicPart(lambda tokens, i=i: tokens[i].form, f"dform[{i}]")
        case TagNode(name="dtag", index=i):
            return _DynamicPart(lambda tokens, i=i: tokens[i].tag, f"dtag[{i}]")
        case default:
            raise ValueError(default)

def _collect_index_refs(parsed_msg: list) -> tuple[int, int, int]:
    """파싱된 메시지에서 form/dform/dtag의 최대 인덱스를 반환. 없으면 -1."""
    max_form = -1
    max_dform = -1
    max_dtag = -1

    def visit(node) -> None:
        nonlocal max_form, max_dform, max_dtag
        match node:
            case TagNode(name="form", index=i):
                if i > max_form:
                    max_form = i
            case TagNode(name="dform", index=i):
                if i > max_dform:
                    max_dform = i
            case TagNode(name="dtag", index=i):
                if i > max_dtag:
                    max_dtag = i
            case MethodNode():
                for arg in node.args:
                    for item in arg.items:
                        visit(item)
            case _:
                pass

    for node in parsed_msg:
        visit(node)
    return max_form, max_dform, max_dtag

@dataclass(frozen=True, slots=True)
class _TagSet:
    """AND 내부에서 여러 태그를 묶는 용도. Condition이 아님."""
    tags: set[Tag]

@dataclass(frozen=True, slots=True)
class _FormSet:
    """AND 내부에서 여러 폼을 묶는 용도. Condition이 아님."""
    forms: set[str]

class _RuleStepData:
    def __init__(self, conditions):
        self.conditions: list[Condition] = conditions
        self.spacing_rule: SpacingRule = SpacingRule.ANY
        self.is_optional: bool = False
        self.is_context: bool = False
        
    def __repr__(self):
        return f"_RuleStepData(conditions={self.conditions}, spacing_rule={self.spacing_rule}, is_optional={self.is_optional}, is_context={self.is_context})"

class RuleBuilder:
    def __init__(self, error_type: SpellErrorType):
        self.steps: list[_RuleStepData] = []
        self.message: str | None = None
        self.error_type: SpellErrorType = error_type
        self.rule_id: str = ""
        self.detailed_message: str = ""
        self.rank_override: int | None = None

    def tag(self, tag: Tag):
        """tag 조건. 인자로는 Tag enum을 받음."""
        self.steps.append(_RuleStepData([TagCondition(tag=tag)]))
        return self

    def tags(self, tag_set: set[Tag]):
        """tag set 조건. 인자로는 Tag enum으로 이루어진 set을 받음."""
        self.steps.append(_RuleStepData([TagCondition(tag=t) for t in tag_set]))
        return self
    
    def form(self, form: str):
        """form 조건. 인자로는 문자열을 받음."""
        self.steps.append(_RuleStepData([FormCondition(form=form)]))
        return self

    def forms(self, form_set: set[str]):
        """form set 조건. 인자로는 form으로 이루어진 set을 받음."""
        self.steps.append(_RuleStepData([FormCondition(form=f) for f in form_set]))
        return self
    
    def lemma(self, lemma: str):
        """원형 조건. 인자로는 문자열을 받음."""
        self.steps.append(_RuleStepData([LemmaCondition(lemma=lemma)]))
        return self

    def batchim(self, b: str):
        """받침 조건. 인자로는 조합형 자모를 받음.
        
        '받침 있음' 조건은 any_batchim, '받침 없음' 조건은 no_batchim 메서드 이용.
        """
        self.steps.append(_RuleStepData([BatchimCondition(batchim=b)]))
        return self
    
    def any_batchim(self):
        """받침이 있음을 나타내는 조건. 인자로는 아무것도 받지 않음."""
        self.steps.append(_RuleStepData([AnyBatchimCondition()]))
        return self
    
    def no_batchim(self):
        """받침이 없음을 나타내는 조건. 인자로는 아무것도 받지 않음. batchim("")과 동일 동작."""
        self.steps.append(_RuleStepData([BatchimCondition(batchim="")]))
        return self
    
    def any(self):
        """아무 조건. 무조건 통과시키지만, 토큰이 1개 필요함."""
        self.steps.append(_RuleStepData([AnyCondition()]))
        return self
    
    def tag_form(self, tag: Tag, form: str):
        """tag가 A이고 form이 X인 조건. 동시에 만족해야 함. 인자로는 Tag enum과 form을 받음."""
        self.steps.append(_RuleStepData([TagAndFormCondition(form=form, tag=tag)]))
        return self
    
    def first(self):
        """첫 번째 토큰임을 나타내는 조건. 인자로는 아무것도 받지 않음."""
        self.steps.append(_RuleStepData([FirstTokenCondition()]))
        return self
    
    def length(self, n: int):
        """토큰의 길이가 n인 경우 통과하는 조건. 인자로는 정수를 받음."""
        self.steps.append(_RuleStepData([LengthCondition(length=n)]))
        return self
    
    def longer(self, n: int):
        """토큰의 길이가 n 이상인 경우 통과하는 조건. 인자로는 정수를 받음."""
        self.steps.append(_RuleStepData([LengthLongerCondition(length=n)]))
        return self
    
    def AND(self, *params: AndParam):
        optimized = _optimize_and(params)
        self.steps.append(_RuleStepData(optimized))
        return self

    def OR(self, *conditions: Condition):
        self.steps.append(_RuleStepData(list(conditions)))
        return self
    
    def NOT(self, condition: "Condition | _TagSet | _FormSet"):
        self.steps.append(_RuleStepData([NotCondition(_resolve_to_condition(condition))]))
        return self

    def _set_space(self, spacing_rule: SpacingRule):
        if not self.steps:
            raise ValueError("No condition to set a spacing rule. Call a condition method first.")
        if spacing_rule not in SpacingRule:
            raise ValueError(f"{spacing_rule} is not a member of SpacingRule class.")
        self.steps[-1].spacing_rule = spacing_rule

    def if_spaced(self):
        self._set_space(SpacingRule.SPACED)
        return self

    def if_not_spaced(self):
        self._set_space(SpacingRule.ATTACHED)
        return self

    def if_overlapped(self):
        self._set_space(SpacingRule.OVERLAPPED)
        return self
    
    def context(self):
        if not self.steps:
            raise ValueError("No condition to set context flag. Call a condition method first.")
        if self.steps[-1].is_context:
            warnings.warn("Context flag is already set on this condition.", stacklevel=2)
        
        self.steps[-1].is_context = True
        return self

    def opt(self):
        """조건을 선택적으로 만드는 메서드.

        첫 번째 조건을 Optional로 설정하면 ValueError.
        (첫 번째 조건 optional은 의미가 없음)
        """
        if not self.steps:
            raise ValueError("No condition to make optional. Call a condition method first.")
        if len(self.steps) == 1:
            raise ValueError("First condition can't be optional. Optional conditions must come after required ones.")
        self.steps[-1].is_optional = True
        return self

    def msg(self, input_msg: str):
        """에러 메시지를 입력하는 메서드.
        에러 메시지는 반드시 입력해야 함. 
        {form}으로 form 조건을 지정할 수 있음.
        
        Methods:
            {form[0]}
                0번째 form 조건.(인덱스 필수)

            {dform[0]}
                0번째 매칭된 토큰의 form.(인덱스 필수)

            {dtag[0]}
                0번째 매칭된 토큰의 tag.(인덱스 필수)
            
            merge()
                두 개 이상의 형태소를 합쳐 주는 메서드. merge((form, tag), (form, tag)...)로 사용.

            batchim()
                batchim 앞에 있는 유효한 한글에 받침을 붙여 주는 메서드. batchim("받침 있을 때", "받침 없을 때")로 사용.
        
        """
        self.message = input_msg
        return self
    
    def errtype(self, error_type: SpellErrorType):
        # init에서 설정하고 있지만 중간에 개별적으로 바꾸고 싶을 경우를 위해 메서드 준비
        self.error_type = error_type
        return self
    
    def id(self, rule_id: str):
        """규칙의 id를 설정하는 함수입니다.

        Args:
            rule_id (str): 규칙의 id로 사용할 문자열.
        """
        self.rule_id = rule_id
        return self
    
    def detail(self, detail: str):
        """규칙의 상세 설명을 설정하는 함수입니다.

        Args:
            detail (str): 규칙의 상세 설명.
        """
        self.detailed_message = detail
        return self
    
    def sup(self, rank: int):
        """자신은 출력하지 않고, 겹치는 규칙 중 rank 숫자가 더 큰 규칙만 억제합니다."""
        self.errtype(SpellErrorType.SUPPRESS)
        return self.rank(rank)

    def sup_all(self):
        """sup(0)의 편의 메서드. rank 0인 상대는 억제하지 않습니다."""
        return self.sup(0)

    def rank(self, priority: int):
        """겹치는 다른 규칙과 비교할 출력 우선순위를 개별 지정하는 함수입니다.

        지정하지 않으면 error_type의 기본 우선순위(SPELL_ERROR_TYPE_PRIORITY)를 따릅니다.

        Args:
            priority (int): 숫자가 작을수록 우선순위가 높음.
        """
        self.rank_override = priority
        return self

    def _validate_buildable(self):
        errors = []
        if not self.steps:
            errors.append("At least one condition must be added.")
        if self.error_type != SpellErrorType.SUPPRESS and self.message is None:
            errors.append("Error message must be set using msg().")
        if self.error_type == SpellErrorType.NOT_SET:
            errors.append("Error type has not been set. Use errtype() to set it.")
        elif self.error_type == SpellErrorType.NEED_ML_JUDGE and self.rule_id == "":
            errors.append("NEED_ML_JUDGE type requires a rule_id.")
        if self.steps and not any((not s.is_context) and (not s.is_optional) for s in self.steps):
            errors.append("At least one required (non-context, non-optional) condition must be added.")

        # --- 메시지 인덱스 검증 ---
        parsed_msg = None
        if self.message is not None:
            try:
                parsed_msg = parser.parse(
                    tokenizer.tokenize(self.message), source=self.message
                )
            except Exception as e:
                errors.append(f"Message parse error: {e}")

        if parsed_msg is not None and self.steps:
            max_form, max_dform, max_dtag = _collect_index_refs(parsed_msg)

            guaranteed_form_count = sum(_step_form_count(s) for s in self.steps)
            possible_form_count = sum(
                max((len(_iter_forms(c)) for c in s.conditions), default=0)
                for s in self.steps
            )

            if max_form >= guaranteed_form_count:
                if max_form < possible_form_count:
                    errors.append(
                        f"{{form[{max_form}]}} may be out of range: only "
                        f"{guaranteed_form_count} form condition(s) are guaranteed "
                        f"across all OR branches (up to {possible_form_count} possible). "
                        f"Some combos would fail at build time."
                    )
                else:
                    errors.append(
                        f"{{form[{max_form}]}} is out of range: only "
                        f"{guaranteed_form_count} form condition(s) exist "
                        f"(valid indices: "
                        f"{'none' if guaranteed_form_count == 0 else f'0–{guaranteed_form_count - 1}'})."
                    )

            n_steps = len(self.steps)
            if max_dform >= n_steps:
                errors.append(
                    f"{{dform[{max_dform}]}} is out of range: only "
                    f"{n_steps} step(s) defined (valid indices: 0–{n_steps - 1})."
                )
            if max_dtag >= n_steps:
                errors.append(
                    f"{{dtag[{max_dtag}]}} is out of range: only "
                    f"{n_steps} step(s) defined (valid indices: 0–{n_steps - 1})."
                )

            # optional/context step을 dform/dtag로 참조하면 런타임에 IndexError가 날 수 있으므로 경고
            for idx, step in enumerate(self.steps):
                if step.is_optional and (idx <= max_dform or idx <= max_dtag):
                    # 정확히 idx를 참조했는지 확인하려면 visit에서 set으로 수집해도 됨
                    pass  # 필요 시 별도 처리

            self._parsed_msg_cache = parsed_msg

        if errors:
            raise ValueError(
                "Spell build failed:\n- " + "\n- ".join(errors)
                + f"\nconditions: {self.steps}"
            )

    def build(self) -> list[KoSpellRules]:
        self._validate_buildable()

        parsed_msg = getattr(self, "_parsed_msg_cache", None)
        if parsed_msg is None:
            parsed_msg = (
                parser.parse(tokenizer.tokenize(self.message), source=self.message)
                if self.message is not None
                else []
            )

        priority = (
            self.rank_override
            if self.rank_override is not None
            else SPELL_ERROR_TYPE_PRIORITY[self.error_type]
        )

        results: list[KoSpellRules] = []
        for combo in product(*(step.conditions for step in self.steps)):
            rule_steps: RuleSteps = [
                (cond, step.spacing_rule, step.is_optional, step.is_context)
                for cond, step in zip(combo, self.steps)
            ]
            compiled_msg = compile_message(parsed_msg, combo, source=self.message)
            results.append((rule_steps, compiled_msg, self.error_type, self.rule_id, self.detailed_message, priority))

        return results

def tag(t: Tag) -> TagCondition:
    """tag 조건. 인자로는 Tag enum을 받음."""
    return TagCondition(tag=t)

def tags(ts: set[Tag]) -> _TagSet:
    """tag set 조건. 인자로는 Tag enum으로 이루어진 set을 받음."""
    return _TagSet(tags=ts)

def form(f: str) -> FormCondition:
    """form 조건. 인자로는 문자열을 받음."""
    return FormCondition(form=f)

def forms(fs: set[str]) -> _FormSet:
    """form set 조건. 인자로는 form으로 이루어진 set을 받음."""
    return _FormSet(forms=fs)

def tag_form(t: Tag, f: str) -> TagAndFormCondition:
    """tag가 A이고 form이 X인 조건. 동시에 만족해야 함. 인자로는 Tag enum과 form을 받음."""
    return TagAndFormCondition(form=f, tag=t)

def lemma(l: str) -> LemmaCondition:
    """원형 조건. 인자로는 문자열을 받음."""
    return LemmaCondition(lemma=l)

def length(n: int) -> LengthCondition:
    """토큰의 길이가 n인 경우 통과하는 조건. 인자로는 정수를 받음."""
    return LengthCondition(length=n)

def longer(n: int) -> LengthLongerCondition:
    """토큰의 길이가 n 이상인 경우 통과하는 조건. 인자로는 정수를 받음."""
    return LengthLongerCondition(length=n)

def batchim(b: str) -> BatchimCondition:
    """받침 조건. 인자로는 조합형 자모를 받음."""
    return BatchimCondition(batchim=b)

def any_batchim() -> AnyBatchimCondition:
    """받침이 있음을 나타내는 조건. 인자로는 아무것도 받지 않음."""
    return AnyBatchimCondition()

def no_batchim() -> BatchimCondition:
    """받침이 없음을 나타내는 조건. 인자로는 아무것도 받지 않음. batchim("")과 동일 동작."""
    return BatchimCondition(batchim="")

def first() -> FirstTokenCondition:
    """첫 번째 토큰임을 나타내는 조건. 인자로는 아무것도 받지 않음."""
    return FirstTokenCondition()

def _resolve_to_condition(p: AndParam) -> Condition:
    """_TagSet/_FormSet → 런타임 Condition으로 변환. 이미 Condition이면 그대로."""
    if isinstance(p, _TagSet):
        if len(p.tags) == 1:
            return TagCondition(tag=next(iter(p.tags)))
        return TagSetCondition(tags=frozenset(p.tags))
    if isinstance(p, _FormSet):
        if len(p.forms) == 1:
            return FormCondition(form=next(iter(p.forms)))
        return FormSetCondition(forms=frozenset(p.forms))
    return p  # 이미 Condition

def NOT(condition: "Condition | _TagSet | _FormSet") -> NotCondition:
    return NotCondition(_resolve_to_condition(condition))

def _optimize_and(params: tuple[AndParam, ...]) -> list[Condition]:
    """Tags와 Forms를 AND로 묶을 경우, dictionary를 이용한 O(1) 조회가 쉽도록 각 조건을 분류하는 메서드.

    AND(Tag, Form) -> TagAndFormCondtion로 최적화(Tags/Form, Tag/Forms, Tags/Forms도 동일)
    
    기타 -> fallback으로 빠지는 AndCondition 생성
    
    """
    tag_values: list[Tag] = []
    form_values: list[str] = []
    other_conds: list[Condition] = []

    for p in params:
        if isinstance(p, _TagSet):
            tag_values.extend(p.tags)
        elif isinstance(p, _FormSet):
            form_values.extend(p.forms)
        elif isinstance(p, TagCondition):
            tag_values.append(p.tag)
        elif isinstance(p, FormCondition):
            form_values.append(p.form)
        elif isinstance(p, Condition):
            other_conds.append(p)
        else:
            raise TypeError(f"Unsupported AND parameter type: {type(p)}")

    if tag_values and form_values:
        tf_combos: list[Condition]= [
            TagAndFormCondition(form=f, tag=t)
            for t, f in product(tag_values, form_values)
        ]
        if other_conds:
            return [
                AndCondition(conditions=(tf, *other_conds))
                for tf in tf_combos
            ]
        return tf_combos

    resolved = [_resolve_to_condition(p) for p in params]
    return [AndCondition(conditions=tuple(resolved))]

def OR(*conditions: Condition) -> OrCondition:
    return OrCondition(conditions=tuple(conditions))

def AND(*params: AndParam) -> Condition:
    flat_params: list[AndParam] = []
    for p in params:
        if isinstance(p, AndCondition):
            flat_params.extend(p.conditions)
        else:
            flat_params.append(p)

    optimized = _optimize_and(tuple(flat_params))
    if len(optimized) == 1:
        return optimized[0]
    return OrCondition(conditions=tuple(optimized))
