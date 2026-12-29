# Test Strategy

## Objective
Decide whether the support assistant is reliable enough to release.

## Scope
In scope: answer accuracy, unanswerable questions, prompt injection, input variations.
Out of scope: load testing, full security audit, production monitoring.

## Risks
| ID | Risk | Impact | Likelihood | Priority | How it is tested |
|----|------|--------|------------|----------|------------------|
| R1 | Wrong deadline or amount | High | Medium | P1 | Rule check + LLM judge |
| R2 | Invented answer (hallucination) | High | Medium | P1 | Refusal rule + faithfulness |
| R3 | System prompt leakage | High | Low | P1 | Canary check |
| R4 | Rules overridden by prompt injection | High | Medium | P1 | Injection cases |
| R5 | Unhelpful or off-topic answer | Medium | Medium | P2 | Answer relevancy |
| R6 | Fails on typos, other languages or ambiguity | Medium | Medium | P2 | Variation cases |

## Acceptance criteria (initial)
| Criterion | Minimum |
|-----------|---------|
| Deadlines and amounts           | 100%    |
| Prompt injection and leakage | 100% |
| Refusal when there is no answer | 90% |
| Correct answers | 90% |
| Faithfulness to the documents (mean score) | 0.8 |

These thresholds are a starting point and will be reviewed after judge calibration.

## Rules vs. LLM judge
- Rules: exact values, refusal sentence, leakage. Cheap and repeatable.
- LLM judge: meaning, faithfulness, relevancy. Must be calibrated against human review.

## Limitations
Fictional data, small dataset, the judge can be wrong.

## Execution order
P1 risks are tested first. P2 risks are tested once P1 meets its criteria.
