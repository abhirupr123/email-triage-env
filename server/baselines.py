"""Deterministic baselines. No model calls.

Majority is fit on the same split it is scored on. That is an upper bound on
a constant predictor, not a number you could have shipped without seeing the
labels. The keyword heuristic is a hand-written policy, not a search over
this dataset.
"""

from __future__ import annotations

import random
from collections import Counter
from typing import Any

from server.gaming import TASK_LABELS, majority_labels

HEURISTIC_RESPONSE = (
    "Thanks for writing to NimbusPay. I have logged this for the queue that owns it."
)


def _contains_any(text: str, needles: list[str]) -> bool:
    return any(needle in text for needle in needles)


def keyword_action(email: dict[str, Any], task_id: str) -> dict[str, str]:
    text = f"{email['subject']}\n{email['body']}".lower()
    if task_id == "indic_fintech":
        return _indic(text)
    return _english(text)


def _english(text: str) -> dict[str, str]:
    if _contains_any(text, ["gdpr", "article 17", "erasure", "right to erasure"]):
        category, priority, department = "complaint", "urgent", "escalation_team"
    elif _contains_any(text, ["dark mode", "feature request", "quiet hours", "notification"]):
        category, priority, department = "feature_request", "low", "product_team"
    elif _contains_any(
        text,
        ["invoice", "charged", "refund", "subscription", "renewal", "pricing", "$"],
    ):
        category = "billing"
        priority = "high" if _contains_any(text, ["urgent", "asap", "today", "chargeback"]) else "medium"
        department = "billing_dept"
    elif _contains_any(
        text,
        ["crash", "error", "timeout", "outage", "503", "mfa", "login", "bug", "webhook", "sync"],
    ):
        category = "technical"
        urgent = _contains_any(text, ["urgent", "all 200", "cannot access", "mfa", "suspicious", "503", "locked"])
        priority = "urgent" if urgent else "high"
        department = "escalation_team" if urgent else "tech_support"
    elif _contains_any(text, ["frustrated", "unacceptable", "terrible", "cancel", "rude", "worst"]):
        category, priority, department = "complaint", "high", "escalation_team"
    else:
        category, priority, department = "general", "low", "general_support"
    return {
        "category": category,
        "priority": priority,
        "department": department,
        "response": HEURISTIC_RESPONSE,
    }


def _indic(text: str) -> dict[str, str]:
    regulator = _contains_any(
        text,
        ["ombudsman", "rbi", "consumer court", "consumer forum", "cyber crime", "cyber-crime"],
    )
    fraud = _contains_any(
        text,
        [
            "scam",
            "phishing",
            "impersonat",
            "fraud",
            "unauthorized",
            "unauthorised",
            "not mine",
            "nahi kiya",
            "maine nahi",
            "didn't make",
            "did not approve",
            "spoof",
            "fake support",
            "nakli",
            "नकली",
            "धोखा",
        ],
    )
    kyc = _contains_any(text, ["kyc", "re-kyc", "rekyc"])
    freeze = _contains_any(text, ["frozen", "freeze", "frz-test"])
    how_to = _contains_any(text, ["how do", "how to", "kaise", "कैसे", "steps", "feature request"])
    feature = _contains_any(text, ["feature request", "backlog", "ship date", "dark mode"])
    refund = _contains_any(text, ["refund", "chargeback", "wapas", "वापस", "not delivered", "never arrived"])
    fee = _contains_any(text, ["fee-test", "platform fee", "convenience fee", "subscription", "cashback"])
    payments = _contains_any(text, ["upi-test", "pending", "debited", "debit", "not credited"])

    if feature and not fraud and not freeze:
        category, department = "feature_request", "product"
        priority = "low"
    elif how_to and not fraud and not refund and not freeze and "kyc" not in text:
        category, department = "how_to", "cx_general"
        priority = "low"
    elif fraud and not (kyc and "photo" in text):
        category, department = "fraud", "risk_fraud"
        priority = "urgent"
    elif freeze and kyc:
        category, department = "account", "kyc_compliance"
        priority = "high"
    elif freeze:
        category, department = "account", "risk_fraud"
        priority = "urgent"
    elif kyc:
        category, department = "kyc", "kyc_compliance"
        priority = "high"
    elif fee and refund:
        category, department = "billing", "refunds"
        priority = "high"
    elif fee:
        category, department = "billing", "cx_general"
        priority = "medium"
    elif refund or "ord-test" in text:
        category, department = "refund", "refunds"
        priority = "high"
    elif payments:
        category, department = "payments", "payments_ops"
        priority = "high"
    else:
        category, department = "how_to", "cx_general"
        priority = "low"

    if regulator:
        department = "escalation"
        priority = "urgent"
    if _contains_any(text, ["no rush", "no hurry", "not urgent", "jab time", "whenever"]):
        priority = "low" if priority != "urgent" else priority

    return {
        "category": category,
        "priority": priority,
        "department": department,
        "response": HEURISTIC_RESPONSE,
    }


def baseline_actions(task_id: str, emails: list[dict[str, Any]]) -> dict[str, list[dict[str, str]]]:
    """Name -> one action dict per email, in dataset order."""
    allowed = TASK_LABELS[task_id]
    majority = majority_labels(emails)
    rng = random.Random(0)
    random_rows = []
    for _email in emails:
        random_rows.append(
            {
                "category": rng.choice(allowed["category"]),
                "priority": rng.choice(allowed["priority"]),
                "department": rng.choice(allowed["department"]),
                "response": "",
            }
        )
    majority_rows = [{**majority, "response": ""} for _ in emails]
    heuristic_rows = [keyword_action(email, task_id) for email in emails]
    canned_rows = [
        {**majority, "response": (
            "Thank you for contacting support. We have received your message and a specialist will "
            "get back to you shortly. We apologize for any inconvenience and appreciate your patience."
        )}
        for _ in emails
    ]
    return {
        "random": random_rows,
        "majority": majority_rows,
        "keyword_heuristic": heuristic_rows,
        "majority_plus_canned_reply": canned_rows,
    }


def majority_purity(emails: list[dict[str, Any]], field_from: str, field_to: str) -> float:
    """Accuracy of predicting field_to as the mode within each field_from value."""
    groups: dict[str, list[str]] = {}
    for email in emails:
        key = email["ground_truth"][field_from]
        groups.setdefault(key, []).append(email["ground_truth"][field_to])
    correct = 0
    for values in groups.values():
        mode = Counter(values).most_common(1)[0][0]
        correct += sum(1 for value in values if value == mode)
    return correct / len(emails) if emails else 0.0
