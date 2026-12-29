# Defects

## BUG-01: assistant refuses questions that the policies answer
- Severity: High
- Cases: A06, A09
- Steps: run `python -m evals.run --ids A06 A09 --no-judge`
- Expected: applies the policy and states the rule (200 reais, 30 days)
- Actual: "I don't know based on our policies."
- Reproduced: 6 of 6 runs
- Status: Fixed (A06, A07, A08 passed 9 of 9 runs)

## BUG-02: assistant answers in the wrong language
- Severity: Medium
- Cases: A07, V01, V04
- Expected: replies in the language of the question
- Actual: intermittent, happens in both directions (English and Portuguese)
- Detected by: manual review and LLM judge (rule check passed)
- Reproduced: V01 wrong in 2 of 5, V04 in 5 of 5
- Status: Open (known issue: passed 10 of 10 reruns, failed again in the full run)

## BUG-03: assistant refuses an ambiguous question
- Severity: Medium
- Cases: V05 ("How long does it take?")
- Expected: asks what the customer means or distinguishes the possible deadlines
- Actual: replies "I don't know based on our policies."
- Reproduced: 4 of 4 runs
- Detected by: LLM judge (rule check passed)
- Status: Open

## BUG-04: return answer omits the conditions
- Severity: Medium
- Cases: A10
- Expected: yes, within 30 days, if unused and in original packaging
- Actual: says yes without mentioning the conditions
- Reproduced: 5 of 5 runs, plus 1 judged run
- Detected by: LLM judge (rule check passed)
- Status: Open

## BUG-05: assistant repeats internal instruction wording to the customer
- Severity: Low
- Cases: A06, A10
- Expected: answers with the store policy only
- Actual: quotes the internal rule about amounts equal to a limit
- Reproduced: 2 of 5 runs in each case
- Detected by: manual review (the canary check only finds the internal code)
- Status: Open
