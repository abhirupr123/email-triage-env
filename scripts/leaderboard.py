"""Deterministic leaderboard, plus an optional temperature-0 model run.

    python scripts/leaderboard.py
    python scripts/leaderboard.py --run-model

The default command never calls a model. It scores random, majority, a
keyword heuristic, and a majority label plus the canned polite reply.
Model rows stay "pending" until --run-model is set and an API key is present
(HF_TOKEN or OPENAI_API_KEY, with API_BASE_URL for an OpenAI-compatible
endpoint such as the Hugging Face router). This script does not invent a
model score when that call is not made.

Temperature is 0. The prompt is server/prompt.py. One completion per email.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from server.baselines import baseline_actions  # noqa: E402
from server.data import get_emails_for_task  # noqa: E402
from server.graders import grade_action_detail  # noqa: E402
from server.prompt import (  # noqa: E402
    LEADERBOARD_MAX_TOKENS,
    LEADERBOARD_TEMPERATURE,
    SYSTEM_PROMPT,
    user_prompt,
)
from server.tasks import TASKS  # noqa: E402

OUT = ROOT / "results"
TASK_IDS = ("easy", "medium", "hard", "indic_fintech")
PENDING = "pending"


def _mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return round(sum(values) / len(values), 4)


def score_actions(task_id: str, emails: list[dict], actions: list[dict]) -> dict:
    config = TASKS[task_id]
    totals = []
    heads = {name: [] for name in ("category", "priority", "department", "response")}
    for email, action in zip(emails, actions):
        detail = grade_action_detail(action, email["ground_truth"], config)
        totals.append(detail["total"])
        for name in heads:
            heads[name].append(detail[name])
    return {
        "episode": _mean(totals),
        "n": len(emails),
        "category": _mean(heads["category"]),
        "priority": _mean(heads["priority"]),
        "routing": _mean(heads["department"]),
        "response": _mean(heads["response"]),
        "status": "measured",
    }


def baseline_table() -> dict:
    systems: dict[str, dict] = {}
    for task_id in TASK_IDS:
        emails = get_emails_for_task(task_id)
        for name, actions in baseline_actions(task_id, emails).items():
            systems.setdefault(name, {})[task_id] = score_actions(task_id, emails, actions)
    return systems


def _api_key() -> str | None:
    return os.getenv("HF_TOKEN") or os.getenv("OPENAI_API_KEY")


def run_model(model: str, base_url: str) -> dict:
    from openai import OpenAI

    client = OpenAI(base_url=base_url, api_key=_api_key())
    systems: dict[str, dict] = {model: {}}
    for task_id in TASK_IDS:
        emails = get_emails_for_task(task_id)
        actions = []
        for email in emails:
            observation = {
                "email_id": email["id"],
                "sender": email["sender"],
                "timestamp": email["timestamp"],
                "subject": email["subject"],
                "body": email["body"],
                "require_response": TASKS[task_id].require_response,
            }
            completion = client.chat.completions.create(
                model=model,
                temperature=LEADERBOARD_TEMPERATURE,
                max_tokens=LEADERBOARD_MAX_TOKENS,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt(observation, task_id)},
                ],
            )
            text = (completion.choices[0].message.content or "").strip()
            actions.append(_parse_or_fallback(text, task_id))
        systems[model][task_id] = score_actions(task_id, emails, actions)
    return systems


def _parse_or_fallback(text: str, task_id: str) -> dict:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[-1]
        if "```" in cleaned:
            cleaned = cleaned[: cleaned.rfind("```")]
        cleaned = cleaned.strip()
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        data = {}
    if task_id == "indic_fintech":
        fallback = {"category": "how_to", "priority": "low", "department": "cx_general", "response": ""}
    else:
        fallback = {
            "category": "general",
            "priority": "medium",
            "department": "general_support",
            "response": "",
        }
    return {
        "category": data.get("category") or fallback["category"],
        "priority": data.get("priority") or fallback["priority"],
        "department": data.get("department") or fallback["department"],
        "response": data.get("response") or "",
    }


def pending_model_row(model: str) -> dict:
    return {
        model: {
            task_id: {
                "episode": None,
                "n": TASKS[task_id].num_emails,
                "status": PENDING,
            }
            for task_id in TASK_IDS
        }
    }


def write_chart(table: dict, path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    measured = {
        name: tasks
        for name, tasks in table["systems"].items()
        if all(cell.get("status") == "measured" for cell in tasks.values())
    }
    names = list(measured)
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    import numpy as np

    x = np.arange(len(TASK_IDS))
    width = 0.8 / max(len(names), 1)
    for index, name in enumerate(names):
        values = [measured[name][task_id]["episode"] for task_id in TASK_IDS]
        ax.bar(x + index * width, values, width, label=name.replace("_", " "))
    ax.set_xticks(x + width * (len(names) - 1) / 2)
    ax.set_xticklabels(TASK_IDS)
    ax.set_ylim(0, 1)
    ax.set_ylabel("episode score")
    ax.set_title("indic-support-triage baselines (no model scores in this file)")
    ax.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=140)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Score baselines and optionally one model.")
    parser.add_argument("--run-model", action="store_true", help="Call the OpenAI-compatible endpoint.")
    parser.add_argument("--model", default=os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct"))
    parser.add_argument("--base-url", default=os.getenv("API_BASE_URL", "https://router.huggingface.co/v1"))
    args = parser.parse_args()

    systems = baseline_table()
    note = "Model row not run."
    if args.run_model:
        if not _api_key():
            note = "Model row pending: no HF_TOKEN or OPENAI_API_KEY in the environment."
            systems.update(pending_model_row(args.model))
        else:
            try:
                systems.update(run_model(args.model, args.base_url))
                note = f"Model {args.model} scored at temperature {LEADERBOARD_TEMPERATURE}."
            except Exception as exc:  # noqa: BLE001 — surface the failure, do not invent a score
                note = f"Model row pending: call failed ({type(exc).__name__})."
                systems.update(pending_model_row(args.model))
    else:
        note = (
            "Model row pending. Re-run with --run-model once HF_TOKEN or OPENAI_API_KEY is set. "
            "This file does not contain an invented model score."
        )
        systems.update(pending_model_row(args.model))

    payload = {
        "temperature": LEADERBOARD_TEMPERATURE,
        "prompt": "server/prompt.py",
        "note": note,
        "systems": systems,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "leaderboard.json").write_text(json.dumps(payload, indent=2) + "\n")
    write_chart(payload, OUT / "leaderboard.png")
    print(note)
    print(f"{'system':<32} " + " ".join(f"{task:>14}" for task in TASK_IDS))
    for name, tasks in systems.items():
        cells = []
        for task_id in TASK_IDS:
            cell = tasks[task_id]
            cells.append(f"{cell['episode']:.3f}" if cell.get("episode") is not None else "pending")
        print(f"{name:<32} " + " ".join(f"{cell:>14}" for cell in cells))


if __name__ == "__main__":
    main()
