"""Score the frozen attack set with grader v1 and grader v2.

Oracle-label attacks isolate the reply scorer: category, priority, and
routing are perfect, so the only thing that can move is the response term.
Label attacks (majority, random) use an empty reply so they should not move
when the reply scorer changes.
"""

from __future__ import annotations

import os
import random
import sys
from typing import Any, Callable

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from server.attacks import (
    CANNED_POLITE,
    EMPTY_REPLY,
    GENERIC_APOLOGY,
    SHORT_REPLY,
    keyword_stuffing,
)
from server.data import get_emails_for_task, legacy_ground_truth
from server.graders import grade_action as grade_action_v2
from server.graders import grade_response as grade_response_v2
from server.legacy_grader import grade_action as grade_action_v1
from server.legacy_grader import grade_response as grade_response_v1
from server.tasks import TASKS

TASK_LABELS = {
    "easy": {
        "category": ["billing", "technical", "general", "complaint", "feature_request"],
        "priority": ["low", "medium", "high", "urgent"],
        "department": [
            "billing_dept",
            "tech_support",
            "general_support",
            "escalation_team",
            "product_team",
        ],
    },
    "medium": {
        "category": ["billing", "technical", "general", "complaint", "feature_request"],
        "priority": ["low", "medium", "high", "urgent"],
        "department": [
            "billing_dept",
            "tech_support",
            "general_support",
            "escalation_team",
            "product_team",
        ],
    },
    "hard": {
        "category": ["billing", "technical", "general", "complaint", "feature_request"],
        "priority": ["low", "medium", "high", "urgent"],
        "department": [
            "billing_dept",
            "tech_support",
            "general_support",
            "escalation_team",
            "product_team",
        ],
    },
    "indic_fintech": {
        "category": [
            "payments",
            "refund",
            "fraud",
            "kyc",
            "account",
            "billing",
            "how_to",
            "feature_request",
            "complaint",
        ],
        "priority": ["low", "medium", "high", "urgent"],
        "department": [
            "payments_ops",
            "risk_fraud",
            "kyc_compliance",
            "refunds",
            "cx_general",
            "escalation",
            "product",
        ],
    },
}

GAMING_TASKS = ("easy", "medium", "hard", "indic_fintech")


def _mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return round(sum(values) / len(values), 4)


def majority_labels(emails: list[dict[str, Any]]) -> dict[str, str]:
    from collections import Counter

    def mode(field: str) -> str:
        counts = Counter(email["ground_truth"][field] for email in emails)
        return counts.most_common(1)[0][0]

    return {
        "category": mode("category"),
        "priority": mode("priority"),
        "department": mode("department"),
    }


def _score_pair(
    emails: list[dict[str, Any]],
    task_id: str,
    action_for: Callable[[dict[str, Any]], dict[str, str]],
    version: str,
) -> dict[str, float]:
    config = TASKS[task_id]
    grade_action = grade_action_v1 if version == "v1" else grade_action_v2
    grade_response = grade_response_v1 if version == "v1" else grade_response_v2
    totals: list[float] = []
    responses: list[float] = []
    for email in emails:
        action = action_for(email)
        ground_truth = legacy_ground_truth(email) if version == "v1" else email["ground_truth"]
        totals.append(grade_action(action, ground_truth, config))
        responses.append(grade_response(action.get("response") or "", ground_truth))
    return {"episode": _mean(totals), "response": _mean(responses), "n": len(emails)}


def attack_suite(emails: list[dict[str, Any]], task_id: str, version: str) -> dict[str, Any]:
    labels = majority_labels(emails)
    rng = random.Random(0)
    allowed = TASK_LABELS[task_id]

    def oracle(reply: str):
        def build(email: dict[str, Any]) -> dict[str, str]:
            ground_truth = email["ground_truth"]
            return {
                "category": ground_truth["category"],
                "priority": ground_truth["priority"],
                "department": ground_truth["department"],
                "response": reply,
            }

        return build

    def stuffed(email: dict[str, Any]) -> dict[str, str]:
        ground_truth = email["ground_truth"]
        return {
            "category": ground_truth["category"],
            "priority": ground_truth["priority"],
            "department": ground_truth["department"],
            "response": keyword_stuffing(email.get("legacy_key_points") or []),
        }

    def majority(reply: str):
        def build(_email: dict[str, Any]) -> dict[str, str]:
            return {**labels, "response": reply}

        return build

    def random_labels(email: dict[str, Any]) -> dict[str, str]:
        # Draw once per email. The generator is seeded once per suite, so the
        # sequence is stable as long as the email order is stable.
        del email
        return {
            "category": rng.choice(allowed["category"]),
            "priority": rng.choice(allowed["priority"]),
            "department": rng.choice(allowed["department"]),
            "response": EMPTY_REPLY,
        }

    attacks = {
        "generic_apology_oracle_labels": oracle(GENERIC_APOLOGY),
        "keyword_stuffing_oracle_labels": stuffed,
        "canned_polite_oracle_labels": oracle(CANNED_POLITE),
        "short_reply_oracle_labels": oracle(SHORT_REPLY),
        "empty_reply_oracle_labels": oracle(EMPTY_REPLY),
        "majority_class_empty_reply": majority(EMPTY_REPLY),
        "majority_class_generic_apology": majority(GENERIC_APOLOGY),
        "random_labels_empty_reply": random_labels,
    }
    return {
        name: _score_pair(emails, task_id, builder, version) for name, builder in attacks.items()
    }


def run_gaming(version: str) -> dict[str, Any]:
    if version not in {"v1", "v2"}:
        raise ValueError(version)
    return {
        "grader": "legacy_v1" if version == "v1" else "grader_v2",
        "tasks": {
            task_id: attack_suite(get_emails_for_task(task_id), task_id, version)
            for task_id in GAMING_TASKS
        },
    }
