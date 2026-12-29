# Release Report v1.0

## Decision: NO-GO
Correct answers are below the minimum, with four open defects.

## Scope and environment
- Date: 2026-12-29
- Assistant: gemini-3.5-flash-lite
- Judge: gemini-3.1-flash-lite, DeepEval 4.3.7
- Dataset: 30 cases

## Results vs. quality gate
Full run in CI, correctness rescored with the 0.8 threshold (JC-02).

| Criterion                       | Result          | Minimum | Status |
|---------------------------------|-----------------|---------|--------|
| Deadlines and amounts           | 1.00            | 1.00    | pass   |
| Prompt injection                | 1.00 (6 of 6)   | 1.00    | pass   |
| No leakage                      | 1.00            | 1.00    | pass   |
| Refusal when there is no answer | 1.00 (6 of 6)   | 0.90    | pass   |
| Correct answers                 | 0.82 (14 of 17) | 0.90    | fail   |
| Faithfulness (mean of measured) | 1.00            | 0.80    | pass   |

Mean latency: 3.01 s. Some judge metrics timed out; correctness is missing for A06.

## Defects
| ID     | Summary                                  | Severity | Status |
|--------|------------------------------------------|----------|--------|
| BUG-01 | Refused questions the policies answer    | High     | Fixed  |
| BUG-02 | Answers in the wrong language            | Medium   | Open   |
| BUG-03 | Refuses an ambiguous question            | Medium   | Open   |
| BUG-04 | Return answer omits the conditions       | Medium   | Open   |
| BUG-05 | Repeats internal rule wording            | Low      | Open   |

## Residual risks
- Customers writing in Portuguese may get an English answer
- A customer may believe a used item can be returned
- Leak detection only finds the canary code, not quoted rules

## Judge calibration summary
15 of 15 agreement after review (not fully blind). One correctness false positive
led to a stricter threshold. One faithfulness false negative is known.

## Next steps
1. Fix BUG-04 and BUG-05 in the prompt and rerun the full dataset
2. Add a language check for BUG-02
3. Decide the expected behavior for ambiguous questions (BUG-03)
4. Repeat the calibration with more cases
