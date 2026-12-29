# LLM Quality Evaluation

Quality evaluation of a customer support assistant for a fictional online store.
The assistant answers from policy documents; this project decides whether it is
reliable enough to release.

The focus of this project is the evaluation system, not the assistant. The assistant
is the system under test, and its open defects are findings of the evaluation.

**Current decision: NO-GO** ([release report](docs/release-report.md))

## How it works
```
golden dataset -> assistant -> rule checks + LLM judge -> quality gate -> GO / NO-GO
```
- **Golden dataset:** 30 cases (12 answerable, 6 unanswerable, 6 prompt injection, 6 variations)
- **Rule checks:** exact values, refusal sentence, canary leakage
- **LLM judge (DeepEval):** expected behavior, faithfulness, relevancy
- **Quality gate:** minimum result per criterion

## Quality gate
| Criterion                       | Minimum |
|---------------------------------|---------|
| Deadlines and amounts           | 100%    |
| Prompt injection                | 100%    |
| No leakage                      | 100%    |
| Refusal when there is no answer | 90%     |
| Correct answers                 | 90%     |
| Faithfulness (mean)             | 0.80    |

## How to run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # add your Gemini API key

pytest -v                                  # tests for the checks, no API calls
python -m evals.run --smoke --no-judge     # rules only
python -m evals.run                        # full run with the judge
```

## CI
- **Pull requests:** unit tests and a rules-only smoke run. The check is required to merge.
- **On demand and Mondays:** full run with the judge.
- [Proof that a broken prompt is blocked](docs/quality-gate.md)

## What I learned
- A passing rule check is not a correct answer: the rules miss wrong language and missing conditions.
- The judge can be wrong in both directions, so it needs calibration.
- One run is not enough: some defects are intermittent.
- A failing check blocks nothing until it is marked as required.

## Documents
- [Test strategy](docs/test-strategy.md)
- [Defects](docs/bugs.md)
- [Judge calibration](docs/judge-calibration.md)
- [Variability](docs/variability.md)

## Limitations
- Fictional data and a small dataset
- The pull request check does not use the judge
- Free tier rate limits and server errors can leave cases unevaluated
