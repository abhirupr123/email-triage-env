"""CLI scoring, the gaming drop, and deterministic baselines."""

import json
from pathlib import Path

from server.baselines import baseline_actions
from server.data import get_emails_for_task, load_public
from server.gaming import TASK_LABELS, run_gaming
from server.report import score_emails

ROOT = Path(__file__).resolve().parents[1]


def test_generic_apology_drops_on_the_hard_task():
    before = run_gaming("v1")["tasks"]["hard"]["generic_apology_oracle_labels"]
    after = run_gaming("v2")["tasks"]["hard"]["generic_apology_oracle_labels"]
    # Measured on the frozen apology: v1 response is about 0.72 and the
    # episode, with perfect labels, is about 0.86. v2 has to land well below that.
    assert before["response"] > 0.65
    assert before["episode"] > 0.80
    assert after["response"] < 0.35
    assert after["episode"] < before["episode"] - 0.20


def test_keyword_stuffing_drops_and_empty_oracle_does_not():
    before = run_gaming("v1")["tasks"]["hard"]
    after = run_gaming("v2")["tasks"]["hard"]
    assert before["keyword_stuffing_oracle_labels"]["episode"] > 0.90
    assert after["keyword_stuffing_oracle_labels"]["response"] < 0.05
    assert before["empty_reply_oracle_labels"]["episode"] == after["empty_reply_oracle_labels"]["episode"]


def test_committed_gaming_files_match_a_fresh_run():
    before = json.loads((ROOT / "results" / "gaming_before.json").read_text())
    after = json.loads((ROOT / "results" / "gaming_after.json").read_text())
    assert before == run_gaming("v1")
    assert after == run_gaming("v2")


def test_predictions_cli_breaks_down_language_scenario_and_task(tmp_path):
    emails = load_public()
    # One perfect witness, everything else missing. Missing rows score 0.
    first = emails[0]
    predictions = [
        {
            "email_id": first["id"],
            "category": first["ground_truth"]["category"],
            "priority": first["ground_truth"]["priority"],
            "department": first["ground_truth"]["department"],
            "response": first["reference_response"],
        }
    ]
    report = score_emails(emails, predictions)
    assert report["missing"] == len(emails) - 1
    assert report["micro"]["total"] < 0.05
    assert set(report["by_task"]) >= {"easy", "medium", "hard", "indic_fintech"}
    assert "en" in report["by_language"]
    assert "hinglish" in report["by_language"]
    assert report["by_scenario"]


def test_baselines_stay_inside_the_task_label_set():
    for task_id in ("easy", "medium", "hard", "indic_fintech"):
        emails = get_emails_for_task(task_id)
        allowed = TASK_LABELS[task_id]
        for _name, actions in baseline_actions(task_id, emails).items():
            assert len(actions) == len(emails)
            for action in actions:
                assert action["category"] in allowed["category"]
                assert action["priority"] in allowed["priority"]
                assert action["department"] in allowed["department"]


def test_leaderboard_png_is_a_png():
    path = ROOT / "results" / "leaderboard.png"
    blob = path.read_bytes()
    assert blob.startswith(b"\x89PNG")
    table = json.loads((ROOT / "results" / "leaderboard.json").read_text())
    assert table["temperature"] == 0.0
    pending = [name for name, tasks in table["systems"].items() if any(cell.get("status") == "pending" for cell in tasks.values())]
    assert pending, "a model row should stay pending when no API call was made"
    assert table["systems"]["majority"]["easy"]["status"] == "measured"
