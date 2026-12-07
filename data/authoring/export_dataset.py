"""Write data/v1 JSONL from the authoring modules and the original English emails.

Run from the repo root while server/data.py still exposes EMAILS, or after
the loader exists: this script does not import server.data. The English bodies
are read from a snapshot taken at export time if present, otherwise from the
authoring snapshot file data/authoring/english_bodies.json.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from data.authoring.common import make_record  # noqa: E402
from data.authoring.english_rubric import RUBRIC  # noqa: E402
from data.authoring.indic_heldout import records as heldout_records  # noqa: E402
from data.authoring.indic_public import records as public_a  # noqa: E402
from data.authoring.indic_rest import records as public_b  # noqa: E402
from server.graders import grade_response, is_prose  # noqa: E402
from server.policy import policy_hits  # noqa: E402

OUT = ROOT / "data" / "v1"
BODIES = Path(__file__).resolve().parent / "english_bodies.json"


def _english_source() -> list[dict]:
    if BODIES.exists():
        return json.loads(BODIES.read_text())
    # First export, while the hackathon dataset module is still in place.
    from server.data import EMAILS  # type: ignore

    snapshot = []
    for email in EMAILS:
        snapshot.append(
            {
                "id": email["id"],
                "subject": email["subject"],
                "body": email["body"],
                "sender": email["sender"],
                "timestamp": email["timestamp"],
                "legacy_key_points": list(email["ground_truth"]["key_points"]),
                "legacy_prohibited": list(email["ground_truth"].get("prohibited") or []),
            }
        )
    BODIES.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
    return snapshot


def _tier(email_id: str) -> str:
    number = int(email_id.split("_")[1])
    if number <= 5:
        return "easy"
    if number <= 15:
        return "medium"
    return "hard"


def english_records() -> list[dict]:
    rows = []
    for src in _english_source():
        rid = src["id"]
        extra = RUBRIC[rid]
        labels = [point["label"] for point in extra["key_points"]]
        if labels != src["legacy_key_points"]:
            raise SystemExit(f"{rid} rubric labels drifted from the hackathon key points")
        rows.append(
            make_record(
                id=rid,
                subject=src["subject"],
                body=src["body"],
                sender=src["sender"],
                timestamp=src["timestamp"],
                language="en",
                script="latin",
                tone="standard",
                scenario=extra["scenario"],
                tier=_tier(rid),
                split="public",
                task_id=_tier(rid),
                category=None,  # placeholder, replaced below
                priority=None,
                department=None,
                key_points=extra["key_points"],
                reference_response=extra["reference_response"],
                rationale=extra["rationale"],
                extra_policy=extra["extra_policy"],
                legacy_prohibited=src["legacy_prohibited"],
            )
        )
        # Category fields come from the snapshot's original ground truth, which
        # make_record cannot see. Patch them from a side channel stored on src
        # after the first run. On the first run EMAILS is imported above.
    return _patch_english_labels(rows)


def _patch_english_labels(rows: list[dict]) -> list[dict]:
    labels_path = Path(__file__).resolve().parent / "english_labels.json"
    if labels_path.exists():
        labels = json.loads(labels_path.read_text())
    else:
        from server.data import EMAILS  # type: ignore

        labels = {
            email["id"]: {
                "category": email["ground_truth"]["category"],
                "priority": email["ground_truth"]["priority"],
                "department": email["ground_truth"]["department"],
            }
            for email in EMAILS
        }
        labels_path.write_text(json.dumps(labels, indent=2) + "\n")
    for row in rows:
        gold = labels[row["id"]]
        row["ground_truth"]["category"] = gold["category"]
        row["ground_truth"]["priority"] = gold["priority"]
        row["ground_truth"]["department"] = gold["department"]
    return rows


def _check(record: dict) -> None:
    ref = record["reference_response"]
    gt = record["ground_truth"]
    if not is_prose(ref):
        raise SystemExit(f"{record['id']} reference is not prose")
    hits = policy_hits(ref, gt)
    if hits:
        raise SystemExit(f"{record['id']} reference trips policy: {hits}")
    lowered = ref.lower()
    for point in gt["key_points"]:
        for cluster in point["all_of"]:
            if not any(phrase.lower() in lowered for phrase in cluster):
                raise SystemExit(
                    f"{record['id']} reference misses a cluster of '{point['label']}': {cluster}"
                )
    score = grade_response(ref, gt)
    if score < 0.8:
        raise SystemExit(f"{record['id']} reference scores {score:.3f}")


def _write(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as handle:
        for row in rows:
            _check(row)
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"wrote {path.name}: {len(rows)}")


def main() -> None:
    english = english_records()
    public = public_a() + public_b()
    heldout = heldout_records()
    ids = [row["id"] for row in english + public + heldout]
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate ids")
    _write(OUT / "english_control.jsonl", english)
    _write(OUT / "indic_fintech_public.jsonl", public)
    _write(OUT / "indic_fintech_heldout.jsonl", heldout)


if __name__ == "__main__":
    main()
