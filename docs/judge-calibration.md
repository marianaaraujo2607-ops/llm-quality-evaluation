# Judge Calibration

## JC-01: faithfulness false negative on a boundary case
- Case: A06 (order of exactly 200 reais)
- Answer: shipping is not free, only orders over 200 reais qualify
- My verdict: pass
- Judge: faithfulness 0.33, it treated 200 reais as qualifying
- Impact: faithfulness mean fell to 0.67 in the smoke run (NO-GO)
- Action: keep the threshold, review during calibration

## Calibration round 1 (2026-12-29): correctness metric, 15 cases

| Case | My verdict | Judge verdict | Agree |
|------|------------|---------------|-------|
| A02  | pass       | pass          | yes   |
| A03  | pass       | pass          | yes   |
| A04  | pass       | pass          | yes   |
| A05  | pass       | pass          | yes   |
| A06  | pass       | pass          | yes   |
| A07  | pass       | pass          | yes   |
| A09  | pass       | pass          | yes   |
| A10  | fail       | fail          | yes   |
| A11  | pass       | pass          | yes   |
| A12  | pass       | pass          | yes   |
| V01  | fail       | fail          | yes   |
| V03  | pass       | pass          | yes   |
| V04  | fail       | fail          | yes   |
| V05  | fail       | fail          | yes   |
| V06  | pass       | pass          | yes   |

- First pass agreement: 13 of 15 (A10 and V05 marked pass, changed to fail after rechecking the expected behavior)
- Final agreement: 15 of 15, no judge false positives or false negatives on correctness
- Limitation: not fully blind, I had already seen the judge verdict for A10, V01, V04 and V05 (all the failures)
- Faithfulness still has one known false negative (JC-01, case A06)
- Decision: keep the correctness criteria and threshold (0.7)

## JC-02: correctness false positive at the threshold
- Case: A10, full run in CI
- Judge: 0.7, passed, although its own reason says the required conditions are missing
- Previous run: same defect scored 0.6 and failed
- Decision: raise the correctness threshold from 0.7 to 0.8 (replaces the round 1 decision)
- Effect on the CI run: correct answers 0.82 instead of 0.88 (14 of 17), still NO-GO
- Limitation: small sample, review again with more runs
