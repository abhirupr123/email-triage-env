"""Dataset shape, the English routing limitation, and the indic routing skill."""

import re

from server.baselines import majority_purity
from server.data import (
    get_emails_for_task,
    load_english,
    load_indic_heldout,
    load_indic_public,
    load_public,
    public_view,
)

PAN = re.compile(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b")
LONG_DIGITS = re.compile(r"\d{10,}")


def test_splits_and_counts():
    assert len(load_english()) == 30
    public = load_indic_public()
    heldout = load_indic_heldout()
    assert 50 <= len(public) <= 80
    assert len(heldout) >= 8
    public_ids = {row["id"] for row in public}
    heldout_ids = {row["id"] for row in heldout}
    assert public_ids.isdisjoint(heldout_ids)
    assert public_ids.isdisjoint({row["id"] for row in load_english()})
    assert [row["id"] for row in get_emails_for_task("indic_fintech")] == [row["id"] for row in public]


def test_no_real_identifiers():
    for row in load_public() + load_indic_heldout():
        blob = " ".join(str(value) for value in row.values())
        assert not PAN.search(blob), row["id"]
        assert not LONG_DIGITS.search(blob), row["id"]
        assert "example.com" in row["sender"] or row["id"].startswith("email_")


def test_indic_tags_and_one_gold_label():
    scenarios = set()
    languages = set()
    for row in load_indic_public():
        assert row["language"] in {"hinglish", "hi", "mixed", "en"}
        assert row["scenario"]
        scenarios.add(row["scenario"])
        languages.add(row["language"])
        ground_truth = row["ground_truth"]
        assert isinstance(ground_truth["category"], str)
        assert isinstance(ground_truth["priority"], str)
        assert isinstance(ground_truth["department"], str)
        assert len(ground_truth["key_points"]) >= 2
        for point in ground_truth["key_points"]:
            assert len(point["all_of"]) >= 2
    required = {
        "upi_pending",
        "debited_not_credited",
        "refund",
        "chargeback",
        "kyc_rejected",
        "account_freeze",
        "fraud_scam",
        "wallet_billing",
        "how_to",
        "feature_request",
    }
    assert required <= scenarios
    assert {"hinglish", "hi", "mixed"} <= languages


def test_english_routing_is_mostly_category():
    """A category -> majority-department map is right on 26 of 30 control emails.

    The four misses are urgent technical cases sent to escalation_team.
    That limitation is locked here so it is not quietly relabelled.
    """
    correct = round(majority_purity(load_english(), "category", "department") * 30)
    assert correct == 26


def test_indic_routing_is_not_a_function_of_category():
    public = load_indic_public()
    purity = majority_purity(public, "category", "department")
    assert purity <= 0.72
    assert purity >= 0.45
    routes_by_category: dict[str, set[str]] = {}
    for row in public:
        ground_truth = row["ground_truth"]
        routes_by_category.setdefault(ground_truth["category"], set()).add(ground_truth["department"])
    assert sum(1 for routes in routes_by_category.values() if len(routes) > 1) >= 5


def test_public_view_hides_the_answer_key():
    hidden = public_view(load_indic_public()[0])
    assert set(hidden) == {"id", "subject", "body", "sender", "timestamp"}
    assert "ground_truth" not in hidden
    assert "reference_response" not in hidden
