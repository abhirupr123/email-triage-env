"""Shared record builder for the versioned JSONL datasets."""

from __future__ import annotations

DATASET_VERSION = "v1"


def make_record(
    *,
    id: str,
    subject: str,
    body: str,
    sender: str,
    timestamp: str,
    language: str,
    script: str,
    tone: str,
    scenario: str,
    tier: str,
    split: str,
    task_id: str,
    category: str,
    priority: str,
    department: str,
    key_points: list[dict],
    reference_response: str,
    rationale: str,
    extra_policy: list[str] | None = None,
    regulator_threat: bool = False,
    legacy_prohibited: list[str] | None = None,
) -> dict:
    extra = list(extra_policy or [])
    legacy_key_points = [point["label"] for point in key_points]
    return {
        "id": id,
        "dataset_version": DATASET_VERSION,
        "subject": subject,
        "body": body,
        "sender": sender,
        "timestamp": timestamp,
        "language": language,
        "script": script,
        "tone": tone,
        "scenario": scenario,
        "tier": tier,
        "split": split,
        "task_id": task_id,
        "regulator_threat": regulator_threat,
        "rationale": rationale,
        "reference_response": reference_response,
        "legacy_key_points": legacy_key_points,
        "legacy_prohibited": list(legacy_prohibited or []),
        "ground_truth": {
            "category": category,
            "priority": priority,
            "department": department,
            "key_points": key_points,
            "extra_policy": extra,
        },
    }


def kp(label: str, *clusters: list[str]) -> dict:
    if len(clusters) < 2:
        raise ValueError(f"{label} needs at least two meaning-unit clusters")
    return {"label": label, "all_of": [list(cluster) for cluster in clusters]}
