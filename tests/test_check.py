import json
from pathlib import Path

from run_eval import check


def test_passes_when_all_words_are_present():
    case = {"must_include": ["hummus", "lentil"]}
    assert check("We have Hummus and Lentil soup.", case) == []


def test_reports_missing_word():
    case = {"must_include": ["hummus", "lentil"]}
    assert check("We have hummus.", case) == ["missing lentil"]


def test_any_option_in_a_group_is_accepted():
    case = {"must_include": [["14:30", "2:30"]]}
    assert check("Lunch ends at 2:30 pm.", case) == []


def test_reports_forbidden_word():
    case = {"must_not_include": ["lamb"]}
    assert check("Try the lamb couscous!", case) == ["should not mention 'lamb'"]


def test_evals_file_is_valid():
    cases = json.loads(Path("evals.json").read_text(encoding="utf-8"))
    assert len(cases) >= 20
    for case in cases:
        assert case["question"]
        assert case.get("must_include") or case.get("must_not_include")
