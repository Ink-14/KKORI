import csv
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from _core import RuleCheckerBuilder

from src.engines import spell_checker
from src.utils.paths import backend_resource_path


def test_checker_passes_csv_pronunciations_to_rust_builder(monkeypatch, tmp_path):
    builder = Mock()
    monkeypatch.setattr(spell_checker, "RuleCheckerBuilder", lambda: builder)
    # Resource lookup must work independently of the process working directory.
    monkeypatch.chdir(tmp_path)

    checker = spell_checker.SpellChecker()

    path = backend_resource_path("src", "tokenizations", "english_pronunciation.csv")
    with path.open(encoding="utf-8", newline="") as file:
        expected = [(row["word"], row["pronunciation"]) for row in csv.DictReader(file)]
    builder.set_english_pronunciations.assert_called_once_with(expected)
    assert ("naver", "네이버") in expected
    assert ("kakaotalk", "카카오톡") in expected
    assert ("daum", "다음") in expected
    checker._ensure_built()
    builder.build.assert_called_once_with()


@pytest.fixture(params=["objects", "tuples"])
def token_batchims(request):
    def enrich(checker, forms):
        tuples = [(form, "NNG", 7, 7 + len(form), len(form), "") for form in forms]
        if request.param == "tuples":
            original = tuples.copy()
            result = checker._tuple_batchims(tuples)
            assert tuples == original
        else:
            tokens = [
                SimpleNamespace(form=form, tag=tag, start=start, end=end, len=length, lemma=lemma)
                for form, tag, start, end, length, lemma in tuples
            ]
            original = [vars(token).copy() for token in tokens]
            result = checker._token_batchims(tokens)
            assert [vars(token) for token in tokens] == original
        return result
    return enrich


@pytest.fixture
def pronunciation_checker():
    checker = spell_checker.SpellChecker()
    checker._ensure_built()
    return checker._checker


@pytest.mark.parametrize("form,pronunciation,expected", [
    ("NAVER", "네이버", 1),
    ("Naver", "네이버", 1),
    ("naver", "네이버", 1),
    ("KakaoTalk", "카카오톡", 2),  # ㄱ
    ("daum", "다음", 17),  # ㅁ
])
def test_registered_word_batchim(pronunciation_checker, token_batchims, form, pronunciation, expected):
    assert token_batchims(pronunciation_checker, [form, pronunciation]) == [expected, expected]


@pytest.mark.parametrize("form", [
    "mykakaotalk", "kakaotalks", "unknown", "NAVER!", "", "123", "ㄱ", "ᆷ", "네이버!",
])
def test_unregistered_token_batchim_is_zero(pronunciation_checker, token_batchims, form):
    assert token_batchims(pronunciation_checker, [form]) == [0]


def test_existing_hangul_batchims_are_preserved(pronunciation_checker, token_batchims):
    forms = [chr(code) for code in range(0xAC00, 0xD7A4)]
    expected = [index % 28 + 1 for index in range(len(forms))]
    assert token_batchims(pronunciation_checker, forms) == expected
    assert token_batchims(pronunciation_checker, ["밥", "NAVER가", "NAVER각"]) == [18, 1, 2]


def test_hangul_result_takes_priority_over_dictionary(token_batchims):
    builder = RuleCheckerBuilder()
    builder.set_english_pronunciations([("네이버", "톡"), ("다음", "네이버")])
    assert token_batchims(builder.build(), ["네이버", "다음"]) == [1, 17]


def test_dictionary_keys_are_ascii_lowercase(token_batchims):
    builder = RuleCheckerBuilder()
    builder.set_english_pronunciations([("KakaoTalk", "카카오톡")])
    assert token_batchims(builder.build(), ["kakaotalk", "KAKAOTALK", "KakaoTalk"]) == [2, 2, 2]


def test_empty_dictionary_does_not_guess_pronunciation(token_batchims):
    assert token_batchims(RuleCheckerBuilder().build(), ["NAVER", "네이버"]) == [0, 1]
