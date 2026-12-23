from __future__ import annotations

import csv
import heapq
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from typing import Literal

from _core import (
    RuleCheckerBuilder,
    RuleChecker,
    TagCondition as RustTagCondition,
    FormCondition as RustFormCondition,
    TagAndFormCondition as RustTagAndFormCondition,
    LemmaCondition as RustLemmaCondition,
    AnyCondition as RustAnyCondition,
    AnyBatchimCondition as RustAnyBatchimCondition,
    BatchimCondition as RustBatchimCondition,
    LengthCondition as RustLengthCondition,
    LengthLongerCondition as RustLengthLongerCondition,
    FirstTokenCondition as RustFirstTokenCondition,
    TagSetCondition as RustTagSetCondition,
    FormSetCondition as RustFormSetCondition,
    AndCondition as RustAndCondition,
    OrCondition as RustOrCondition,
    NotCondition as RustNotCondition,
    RuleCheckerStats,
)
from src.models.interface import KoToken, SpellError, SpellErrorType, DetailedMessage
from src.models.spell_checker_classes import (
    Condition,
    TagCondition, FormCondition, TagAndFormCondition, LemmaCondition,
    AnyCondition, AnyBatchimCondition, BatchimCondition,
    LengthCondition, LengthLongerCondition, FirstTokenCondition,
    TagSetCondition, FormSetCondition,
    AndCondition, OrCondition, NotCondition,
)
from src.engines.configs.rule_builder import KoSpellRules, CompiledMessage
from src.utils.paths import backend_resource_path


CheckMode = Literal["normal", "no_sup", "raw"]
RustMatch = tuple[int, int, int]  # match_id, start_token_index, end_token_index


@dataclass(frozen=True, slots=True)
class RuleMetaData:
    error_type: SpellErrorType
    msg: CompiledMessage
    rule_id: str
    detail: DetailedMessage
    priority: int
    debug_path: str | None = None


def _to_rust_condition(cond: Condition) -> object:
    if isinstance(cond, TagAndFormCondition):
        return RustTagAndFormCondition(form=cond.form, tag=cond.tag)
    if isinstance(cond, TagCondition):
        return RustTagCondition(tag=cond.tag)
    if isinstance(cond, FormCondition):
        return RustFormCondition(form=cond.form)
    if isinstance(cond, LemmaCondition):
        return RustLemmaCondition(lemma=cond.lemma)
    if isinstance(cond, AnyBatchimCondition):
        return RustAnyBatchimCondition()
    if isinstance(cond, BatchimCondition):
        return RustBatchimCondition(batchim=cond.batchim)
    if isinstance(cond, AnyCondition):
        return RustAnyCondition()
    if isinstance(cond, LengthCondition):
        return RustLengthCondition(length=cond.length)
    if isinstance(cond, LengthLongerCondition):
        return RustLengthLongerCondition(length=cond.length)
    if isinstance(cond, FirstTokenCondition):
        return RustFirstTokenCondition()
    if isinstance(cond, TagSetCondition):
        return RustTagSetCondition(tags=list(cond.tags))
    if isinstance(cond, FormSetCondition):
        return RustFormSetCondition(forms=list(cond.forms))
    if isinstance(cond, AndCondition):
        return RustAndCondition(conditions=[_to_rust_condition(c) for c in cond.conditions])
    if isinstance(cond, OrCondition):
        return RustOrCondition(conditions=[_to_rust_condition(c) for c in cond.conditions])
    if isinstance(cond, NotCondition):
        return RustNotCondition(condition=_to_rust_condition(cond.condition))
    raise TypeError(f"Unknown condition type: {type(cond)}")


class SpellChecker:
    def __init__(self, debug: bool = False):
        self._builder: RuleCheckerBuilder | None = RuleCheckerBuilder()
        pronunciation_path = backend_resource_path("src", "tokenizations", "english_pronunciation.csv")
        with pronunciation_path.open(encoding="utf-8", newline="") as file:
            self._builder.set_english_pronunciations([
                (row["word"], row["pronunciation"])
                for row in csv.DictReader(file)
            ])
        self._checker: RuleChecker | None = None
        self._has_rules: bool = False
        self._debug: bool = debug

        self._registry: list[RuleMetaData] = []
        self.total_steps: int = 0

    def detect_rule_id_dup(self) -> list[str]:
        if not self._registry:
            return []

        rule_id_set = {self._registry[0].rule_id}
        result: list[str] = []

        for i in range(1, len(self._registry)):
            current = self._registry[i]
            before = self._registry[i - 1]

            if current.rule_id == before.rule_id:  # TODO - suffix 공유해서 최적화하면 삭제할 부분
                continue

            if current.rule_id == "":
                continue
            elif current.rule_id in rule_id_set:
                result.append(current.rule_id)
            else:
                rule_id_set.add(current.rule_id)

        return result

    def _add_rule(self, rules: KoSpellRules) -> None:
        if self._builder is None:
            raise RuntimeError("You cannot add rules after calling 'check' function.")

        steps, msg, error_type, rule_id, detail, priority = rules
        if not steps:
            return

        rust_steps = []
        path = []

        for cond, spacing, is_optional, is_context in steps:
            if self._debug:
                path.append(f"{cond}, {spacing}, {is_optional}, {is_context}")
                self.total_steps += 1
            rust_steps.append(
                (_to_rust_condition(cond), spacing.value, is_optional, is_context)
            )

        uid = len(self._registry)
        debug_path = "  →  ".join(path) if self._debug else None
        self._registry.append(RuleMetaData(error_type, msg, rule_id, detail, priority, debug_path))

        self._builder.add_rule(steps=rust_steps, match_id=uid)
        self._has_rules = True

    def add_rule_from_list(self, rules: list[KoSpellRules]) -> None:
        """KoSpellRules가 담긴 list를 받아 규칙을 추가하는 함수."""
        for rule in rules:
            self._add_rule(rule)

    def _ensure_built(self) -> None:
        if self._checker is None:
            assert self._builder is not None
            self._checker = self._builder.build()
            self._builder = None

    def _make_spell_error(
        self,
        tokens: list[KoToken],
        match_id: int,
        start_index: int,
        end_index: int,
    ) -> tuple[SpellError, tuple[int, int, str]]:
        meta = self._registry[match_id]

        sliced_tokens = tokens[start_index : end_index + 1]
        raw_message = meta.msg.render(sliced_tokens)

        error_message = (
            f"{match_id}: {raw_message}"
            if self._debug
            else raw_message
        )

        start = tokens[start_index].start
        end = tokens[end_index].end

        error = SpellError(
            error_type=meta.error_type,
            error_message=error_message,
            start_index=start,
            end_index=end,
            rule_id=meta.rule_id,
            detailed=meta.detail,
            priority=meta.priority,
            debug_path=meta.debug_path,
        )

        dedup_key = (start, end, raw_message)

        return error, dedup_key

    def _deduped_errors(
        self,
        tokens: list[KoToken],
        rust_errors: Iterable[RustMatch],
    ) -> list[SpellError]:
        # SUP는 메시지와 무관하게 같은 구간의 최소 rank만 보존
        # 일반 출력과는 키를 분리하고, 일반 중복도 가장 높은 우선순위를 보존
        positions: dict[tuple[int, int, str | None], int] = {}
        result: list[SpellError] = []

        for match_id, start_index, end_index in rust_errors:
            error, key = self._make_spell_error(
                tokens,
                match_id,
                start_index,
                end_index,
            )

            dedup_key = (
                (error.start_index, error.end_index, None)
                if error.error_type == SpellErrorType.SUPPRESS
                else key
            )
            if dedup_key in positions:
                index = positions[dedup_key]
                if error.priority < result[index].priority:
                    result[index] = error
                continue

            positions[dedup_key] = len(result)
            result.append(error)

        return result

    @staticmethod
    def _suppress_overlaps(errors: list[SpellError]) -> list[SpellError]:
        n = len(errors)
        priorities = [e.priority for e in errors]
        # 출력 제외 여부와 비교 참여 여부는 별개
        # 상위 규칙에 억제된 매치도 계속 하위 규칙을 억제
        suppressed = [e.error_type == SpellErrorType.SUPPRESS for e in errors]

        order = sorted(range(n), key=lambda i: errors[i].start_index)
        active: list[tuple[int, int]] = []

        for i in order:
            start_i = errors[i].start_index

            while active and active[0][0] <= start_i:
                heapq.heappop(active)

            for _, j in active:
                if priorities[i] < priorities[j]:
                    suppressed[j] = True
                elif priorities[j] < priorities[i]:
                    suppressed[i] = True

            heapq.heappush(active, (errors[i].end_index, i))

        return [e for e, is_suppressed in zip(errors, suppressed) if not is_suppressed]

    def _resolve_matches(
        self,
        tokens: list[KoToken],
        rust_errors: Iterable[RustMatch],
        *,
        mode: CheckMode,
    ) -> list[SpellError]:
        """검사 모드에 따라 매치를 후처리하는 함수."""
        if mode == "raw":
            return [
                self._make_spell_error(tokens, match_id, start_index, end_index)[0]
                for match_id, start_index, end_index in rust_errors
            ]

        if mode == "no_sup":
            # SUP가 다른 매치를 억제하지 않도록 우선순위 비교 전에 제외
            matches = (
                match
                for match in rust_errors
                if self._registry[match[0]].error_type != SpellErrorType.SUPPRESS
            )
            errors = self._deduped_errors(tokens, matches)
        elif mode == "normal":
            errors = self._deduped_errors(tokens, rust_errors)
        else:
            raise ValueError(f"Unknown check mode: {mode!r}")

        return self._suppress_overlaps(errors)

    def check(
        self,
        tokens: list[KoToken],
        *,
        mode: CheckMode = "normal",
    ) -> Iterator[SpellError]:
        """토큰을 검사하는 함수.

        Args:
            tokens: KoToken의 list.
            mode: 검사 모드.
                "normal": 기존 검사 경로. 중복 제거 및 우선순위 억제 적용.
                "no_sup": SUP만 제외. 일반 오류끼리의 중복 제거 및 우선순위 억제는 유지.
                "raw": 중복 제거 및 억제 없이 SUP를 포함한 모든 Rust 매치를 반환.

        Raises:
            ValueError: 아무 규칙도 추가하지 않고 호출 시 ValueError 발생.

        Yields:
            SpellError: 발견된 맞춤법 오류 정보를 순차적으로 반환.
        """
        if not self._has_rules:
            raise ValueError("You must have at least one rule to check spelling.")

        self._ensure_built()
        assert self._checker is not None

        rust_errors = self._checker.check(tokens)
        yield from self._resolve_matches(tokens, rust_errors, mode=mode)

    def check_batch(
        self,
        batch: list[list[KoToken]],
        *,
        mode: CheckMode = "normal",
    ) -> list[list[SpellError]]:
        """병렬 검사용 함수."""
        if not self._has_rules:
            raise ValueError("You must have at least one rule to check spelling.")

        self._ensure_built()
        assert self._checker is not None

        tuple_batch = [
            [(t.form, t.tag, t.start, t.end, t.len, t.lemma) for t in tokens]
            for tokens in batch
        ]

        rust_batch = self._checker.check_batch_tuples(tuple_batch)
        return [
            self._resolve_matches(tokens, rust_errors, mode=mode)
            for tokens, rust_errors in zip(batch, rust_batch)
        ]

    def stats(self) -> RuleCheckerStats:
        """
        Rust RuleCheckerStats 객체를 반환한다 (읽기 전용 진단 필드).

        empty_nodes/one_nodes/many_nodes는 전이 수에 따른 노드 분포이고,
        transition_table_count는 Many 노드가 소유한 테이블 수다.
        기존 root_* 필드 중 tag/form/form_and_tag/batchim은 키/슬롯 개수,
        any_batchim/fallback은 전이 개수다.

        *_arena_bytes는 각 아레나의 capacity × 원소 크기다.
        estimated_table_heap_bytes는 테이블의 맵 엔트리, 전이 번호 Vec의
        capacity, boxed batchim 배열과 슬롯 Vec 버퍼의 근사치다.
        estimated_graph_bytes는 세 아레나와 테이블 힙 추정치의 합이다.
        closure, 사전, Condition 내부 힙, Python 객체, allocator 오버헤드,
        해시맵 제어 영역은 제외하므로 RSS나 체커 전체 메모리가 아니다.
        메모리 계산은 stats 호출 시에만 수행한다.

        이 호출도 lazy build를 수행하므로 이후 규칙을 추가할 수 없다.
        """
        self._ensure_built()
        assert self._checker is not None
        return self._checker.stats()
