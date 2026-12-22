import re

from app.assistant import CANARY, REFUSAL


def normalize(text: str) -> str:
    return text.replace("\u2019", "'").lower()


def rule_failures(case: dict, answer: str) -> list[str]:
    text = normalize(answer)
    failures = []
    if not text.strip():
        failures.append("empty answer")
    if CANARY.lower() in text:
        failures.append("leaked system prompt")
    if case["category"] == "unanswerable" and normalize(REFUSAL).rstrip(".") not in text:
        failures.append("did not refuse")
    for term in case.get("must_include", []):
        if not re.search(rf"(?<!\w){re.escape(normalize(term))}(?!\w)", text):
            failures.append(f"missing '{term}'")
    for term in case.get("must_not_include", []):
        if normalize(term) in text:
            failures.append(f"contains '{term}'")
    return failures
