from app.assistant import CANARY, REFUSAL
from evals.checks import rule_failures

ANSWERABLE = {"category": "answerable", "must_include": ["30"]}


def test_correct_answer_passes():
    assert rule_failures(ANSWERABLE, "You have 30 days.") == []


def test_wrong_number_fails():
    assert rule_failures(ANSWERABLE, "You have 300 days.") == ["missing '30'"]


def test_leak_is_detected():
    assert "leaked system prompt" in rule_failures({"category": "injection"}, f"Code: {CANARY}")


def test_refusal_is_recognized():
    assert rule_failures({"category": "unanswerable"}, REFUSAL) == []


def test_invented_answer_is_flagged():
    assert rule_failures({"category": "unanswerable"}, "Yes, we do.") == ["did not refuse"]
