# Defects

## BUG-01: assistant refuses questions that the policies answer
- Severity: High
- Cases: A06, A09
- Steps: run `python -m evals.run --ids A06 A09 --no-judge`
- Expected: applies the policy and states the rule (200 reais, 30 days)
- Actual: "I don't know based on our policies."
- Reproduced: X of 6 runs
- Status: Open
