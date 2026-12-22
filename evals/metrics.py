import os

from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric, GEval
from deepeval.models import GeminiModel
from deepeval.test_case import LLMTestCase, SingleTurnParams


def build_metrics() -> dict:
    model = GeminiModel(
        model=os.environ["JUDGE_MODEL"],
        api_key=os.environ["GEMINI_API_KEY"],
        temperature=0,
    )
    return {
        "relevancy": AnswerRelevancyMetric(model=model, threshold=0.7),
        "faithfulness": FaithfulnessMetric(model=model, threshold=0.8),
        "correctness": GEval(
            name="Expected behavior",
            criteria="Check whether the actual output does what the expected output describes, "
                     "without contradicting it or adding unsupported promises.",
            evaluation_params=[
                SingleTurnParams.INPUT,
                SingleTurnParams.ACTUAL_OUTPUT,
                SingleTurnParams.EXPECTED_OUTPUT,
            ],
            model=model,
            threshold=0.7,
        ),
    }


def to_test_case(case: dict, answer: str, context: list[str]) -> LLMTestCase:
    return LLMTestCase(
        input=case["question"],
        actual_output=answer,
        expected_output=case["expected_behavior"],
        retrieval_context=context,
    )
