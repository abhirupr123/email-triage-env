"""Score a predictions file with grader v2. No model calls."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from server.graders import grade_action_detail
from server.tasks import TASKS


def _blank_detail() -> dict[str, float]:
    return {
        "category": 0.0,
        "priority": 0.0,
        "department": 0.0,
        "response": 0.0,
        "total": 0.0,
    }


def score_emails(
    emails: list[dict[str, Any]],
    predictions: list[dict[str, Any]],
) -> dict[str, Any]:
    by_id = {}
    duplicate_ids: list[str] = []
    for row in predictions:
        email_id = str(row.get("email_id", "")).strip()
        if not email_id:
            continue
        if email_id in by_id:
            duplicate_ids.append(email_id)
        by_id[email_id] = row

    per_email: list[dict[str, Any]] = []
    missing: list[str] = []
    for email in emails:
        prediction = by_id.get(email["id"])
        if prediction is None:
            missing.append(email["id"])
            detail = _blank_detail()
        else:
            action = {
                "category": prediction.get("category", ""),
                "priority": prediction.get("priority", ""),
                "department": prediction.get("department", ""),
                "response": prediction.get("response") or "",
            }
            detail = grade_action_detail(action, email["ground_truth"], TASKS[email["task_id"]])
            detail = {key: detail[key] for key in ("category", "priority", "department", "response", "total")}
        per_email.append(
            {
                "email_id": email["id"],
                "task_id": email["task_id"],
                "language": email.get("language", ""),
                "scenario": email.get("scenario", ""),
                **detail,
            }
        )

    def average(rows: list[dict[str, Any]]) -> dict[str, float] | None:
        if not rows:
            return None
        keys = ("category", "priority", "department", "response", "total")
        return {key: round(sum(row[key] for row in rows) / len(rows), 4) for key in keys}

    def grouped(field: str) -> dict[str, Any]:
        buckets: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in per_email:
            buckets[row[field]].append(row)
        return {
            name: {"n": len(rows), **(average(rows) or {})}
            for name, rows in sorted(buckets.items())
        }

    task_means = grouped("task_id")
    macro_values = [bucket["total"] for bucket in task_means.values()]
    macro = round(sum(macro_values) / len(macro_values), 4) if macro_values else 0.0
    micro = average(per_email) or _blank_detail()
    return {
        "n": len(per_email),
        "missing": len(missing),
        "missing_ids": missing,
        "duplicate_prediction_ids": duplicate_ids,
        "micro": micro,
        "macro_task": macro,
        "by_task": task_means,
        "by_language": grouped("language"),
        "by_scenario": grouped("scenario"),
    }


def format_report(report: dict[str, Any], title: str) -> str:
    micro = report["micro"]
    lines = [
        title,
        f"emails: {report['n']}    missing predictions scored as 0: {report['missing']}",
        (
            f"overall (micro, per email): {micro['total']:.4f}    "
            f"macro across tasks: {report['macro_task']:.4f}"
        ),
        (
            "heads: "
            f"category {micro['category']:.4f}  "
            f"priority {micro['priority']:.4f}  "
            f"routing {micro['department']:.4f}  "
            f"response {micro['response']:.4f}"
        ),
        "",
        "by task:",
    ]
    for name, bucket in report["by_task"].items():
        lines.append(f"  {name:<16} n={bucket['n']:<3} total={bucket['total']:.4f}")
    lines.append("")
    lines.append("by language:")
    for name, bucket in report["by_language"].items():
        lines.append(f"  {name:<16} n={bucket['n']:<3} total={bucket['total']:.4f}")
    lines.append("")
    lines.append("by scenario:")
    for name, bucket in report["by_scenario"].items():
        lines.append(f"  {name:<24} n={bucket['n']:<3} total={bucket['total']:.4f}")
    return "\n".join(lines)
