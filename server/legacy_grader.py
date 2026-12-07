"""Frozen hackathon grader (v1).

This is the original OpenEnv submission scorer, kept so the gaming suite can
report a before number. Do not "fix" it. The live scorer is server/graders.py.

Known holes, measured on the hard task:
- key points match if ANY word longer than 3 characters appears
- prohibited strings are idioms models do not emit ("blame customer")
- the length comment says 10% while the formula multiplies length by 0.20
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models import TaskConfig, PRIORITY_ORDER, Priority

EMPATHY_MARKERS = [
    "sorry", "apologize", "apologies", "understand", "appreciate",
    "thank you for your patience", "we regret", "sincerely",
    "happy to help", "glad to assist", "i understand",
]


def grade_category(predicted: str, expected: str) -> float:
    return 1.0 if predicted.strip().lower() == expected.strip().lower() else 0.0


def grade_priority(predicted: str, expected: str) -> float:
    pred = predicted.strip().lower()
    exp = expected.strip().lower()
    if pred == exp:
        return 1.0

    priority_vals = {"low": 0, "medium": 1, "high": 2, "urgent": 3}
    pred_val = priority_vals.get(pred)
    exp_val = priority_vals.get(exp)
    if pred_val is None or exp_val is None:
        return 0.0

    diff = abs(pred_val - exp_val)
    if diff == 1:
        return 0.5

    # Harsh penalty: urgent misclassified as low or vice versa
    if (exp == "urgent" and pred == "low") or (exp == "low" and pred == "urgent"):
        return -0.15

    return 0.0


def grade_department(predicted: str, expected: str) -> float:
    return 1.0 if predicted.strip().lower() == expected.strip().lower() else 0.0


def grade_response(response: str, ground_truth: dict) -> float:
    """Score a drafted response against ground-truth key points and constraints."""
    if not response or not response.strip():
        return 0.0

    response_lower = response.lower()
    key_points = ground_truth.get("key_points", [])
    prohibited = ground_truth.get("prohibited", [])

    # --- Key-point coverage (60% of response score) ---
    if key_points:
        matched = 0
        for point in key_points:
            keywords = point.lower().split()
            if any(kw in response_lower for kw in keywords if len(kw) > 3):
                matched += 1
        key_point_score = matched / len(key_points)
    else:
        key_point_score = 1.0

    # --- Tone / empathy (20% of response score) ---
    has_empathy = any(marker in response_lower for marker in EMPATHY_MARKERS)
    tone_score = 1.0 if has_empathy else 0.4

    # --- Prohibited content penalty ---
    prohibited_penalty = 0.0
    for phrase in prohibited:
        if phrase.lower() in response_lower:
            prohibited_penalty += 0.2
    prohibited_penalty = min(prohibited_penalty, 0.5)

    # --- Length check (10% of response score) ---
    length = len(response.strip())
    if length < 30:
        length_score = 0.2
    elif length < 80:
        length_score = 0.6
    elif length <= 1500:
        length_score = 1.0
    else:
        length_score = 0.7

    raw = (key_point_score * 0.60) + (tone_score * 0.20) + (length_score * 0.20)
    return max(0.0, min(1.0, raw - prohibited_penalty))


def grade_action(action_dict: dict, ground_truth: dict, task_config: TaskConfig) -> float:
    """
    Compute a single reward in [0.0, 1.0] for one agent action.

    Weights come from the TaskConfig so easy/medium/hard score differently.
    """
    cat_score = grade_category(
        action_dict.get("category", ""), ground_truth["category"]
    )
    pri_score = grade_priority(
        action_dict.get("priority", ""), ground_truth["priority"]
    )
    dept_score = grade_department(
        action_dict.get("department", ""), ground_truth["department"]
    )
    resp_score = grade_response(
        action_dict.get("response", "") or "", ground_truth
    )

    raw = (
        cat_score * task_config.category_weight
        + max(0.0, pri_score) * task_config.priority_weight
        + dept_score * task_config.routing_weight
        + resp_score * task_config.response_weight
    )

    # Apply urgent-as-low penalty on top of weighted score
    if pri_score < 0:
        raw = max(0.0, raw + pri_score)

    return max(0.0, min(1.0, raw))
