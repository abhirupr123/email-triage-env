"""Score a predictions JSONL file. No model and no network.

Each line is a JSON object:
    {"email_id", "category", "priority", "department", "response"}

Missing emails score 0, so dropping the hard ones does not raise the mean.

    python scripts/score_predictions.py predictions.jsonl
    python scripts/score_predictions.py predictions.jsonl --split heldout
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from server.data import load_indic_heldout, load_indic_public, load_public  # noqa: E402
from server.report import format_report, score_emails  # noqa: E402

SPLITS = {
    "public": load_public,
    "english": lambda: [row for row in load_public() if row["task_id"] in {"easy", "medium", "hard"}],
    "indic": load_indic_public,
    "heldout": load_indic_heldout,
}


def load_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Score triage predictions without a model.")
    parser.add_argument("predictions", type=Path)
    parser.add_argument(
        "--split",
        choices=sorted(SPLITS),
        default="public",
        help="Which emails to score. heldout is separated and not the default.",
    )
    args = parser.parse_args()
    emails = SPLITS[args.split]()
    predictions = load_jsonl(args.predictions)
    report = score_emails(emails, predictions)
    print(format_report(report, f"indic-support-triage score ({args.split})"))


if __name__ == "__main__":
    main()
