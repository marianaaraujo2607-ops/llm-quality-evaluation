# Judge Calibration

## JC-01: faithfulness false negative on a boundary case
- Case: A06 (order of exactly 200 reais)
- Answer: shipping is not free, only orders over 200 reais qualify
- My verdict: pass
- Judge: faithfulness 0.33, it treated 200 reais as qualifying
- Impact: faithfulness mean fell to 0.67 in the smoke run (NO-GO)
- Action: keep the threshold, review during calibration
