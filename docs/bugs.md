# Defects

## BUG-01: assistant refuses questions that the policies answer
- Severity: High
- Cases: A06, A09
- Steps: run `python -m evals.run --ids A06 A09 --no-judge`
- Expected: applies the policy and states the rule (200 reais, 30 days)
- Actual: "I don't know based on our policies."
- Reproduced: 6 of 6 runs
- Status: Fixed (A06, A07, A08 passed 9 of 9 runs)

## BUG-02: assistant answers an English question in Portuguese
- Severity: Medium
- Cases: A07
- Expected: replies in the language of the question
- Actual: 1 of 3 runs answered in Portuguese
- Detected by: manual review (rule check passed)
- Status: Fixed (V01 and A07 answered in the right language in 5 of 5 runs each)
