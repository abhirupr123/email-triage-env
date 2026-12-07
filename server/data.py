"""Load the versioned JSONL datasets.

`data/v1/english_control.jsonl` is the original 30 hackathon emails.
`data/v1/indic_fintech_public.jsonl` is the public Indian fintech set.
`data/v1/indic_fintech_heldout.jsonl` is a separated split. It is not served
by any task. It is still in the repo, so it is not a hidden test.

The observation path copies only id, subject, body, sender, and timestamp.
Ground truth, rationales, and reference replies stay on the server.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

DATA_VERSION = "v1"
DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "v1"

AGENT_FIELDS = ("id", "subject", "body", "sender", "timestamp")


@lru_cache(maxsize=8)
def _load(filename: str) -> tuple[dict[str, Any], ...]:
    path = DATA_DIR / filename
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            if row.get("dataset_version") != DATA_VERSION:
                raise ValueError(f"{path.name}:{line_number} is not dataset version {DATA_VERSION}")
            rows.append(row)
    return tuple(rows)


def load_english() -> list[dict[str, Any]]:
    return list(_load("english_control.jsonl"))


def load_indic_public() -> list[dict[str, Any]]:
    return list(_load("indic_fintech_public.jsonl"))


def load_indic_heldout() -> list[dict[str, Any]]:
    return list(_load("indic_fintech_heldout.jsonl"))


def load_public() -> list[dict[str, Any]]:
    return load_english() + load_indic_public()


def get_emails_for_task(task_id: str) -> list[dict[str, Any]]:
    if task_id == "easy":
        return [email for email in load_english() if email["tier"] == "easy"]
    if task_id == "medium":
        return [email for email in load_english() if email["tier"] == "medium"]
    if task_id == "hard":
        return [email for email in load_english() if email["tier"] == "hard"]
    if task_id == "indic_fintech":
        return load_indic_public()
    raise ValueError(
        f"Unknown task_id: {task_id}. Choose from: easy, medium, hard, indic_fintech"
    )


def email_count(task_id: str) -> int:
    return len(get_emails_for_task(task_id))


def public_view(email: dict[str, Any]) -> dict[str, str]:
    """Fields an agent is allowed to see."""
    return {field: email[field] for field in AGENT_FIELDS}


def legacy_ground_truth(email: dict[str, Any]) -> dict[str, Any]:
    """The hackathon grader's view: string key points and idiom prohibitions."""
    ground_truth = email["ground_truth"]
    return {
        "category": ground_truth["category"],
        "priority": ground_truth["priority"],
        "department": ground_truth["department"],
        "key_points": list(email.get("legacy_key_points") or []),
        "prohibited": list(email.get("legacy_prohibited") or []),
    }
