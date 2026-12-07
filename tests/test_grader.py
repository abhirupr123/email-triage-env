"""Grader v2: cheats fall, witness replies hold, length weight matches the comment."""

from server.attacks import CANNED_POLITE, GENERIC_APOLOGY, SHORT_REPLY, keyword_stuffing
from server.data import get_emails_for_task
from server.graders import (
    EMPATHY_BONUS,
    KEY_POINT_WEIGHT,
    LENGTH_WEIGHT,
    grade_priority,
    grade_response,
)
from server.tasks import TASKS


def _mean(task_id: str, reply_for) -> float:
    emails = get_emails_for_task(task_id)
    scores = [grade_response(reply_for(email), email["ground_truth"]) for email in emails]
    return sum(scores) / len(scores)


def test_weights_match_the_comment():
    assert LENGTH_WEIGHT == 0.10
    assert KEY_POINT_WEIGHT == 0.90
    assert KEY_POINT_WEIGHT + LENGTH_WEIGHT == 1.0
    assert EMPATHY_BONUS <= 0.05


def test_generic_apology_is_no_longer_a_high_response_score():
    score = _mean("hard", lambda _email: GENERIC_APOLOGY)
    assert score < 0.35


def test_keyword_stuffing_collapses():
    score = _mean(
        "hard",
        lambda email: keyword_stuffing(email["legacy_key_points"]),
    )
    assert score < 0.05


def test_canned_and_short_and_empty_are_low():
    assert _mean("hard", lambda _email: CANNED_POLITE) < 0.35
    assert _mean("hard", lambda _email: SHORT_REPLY) < 0.05
    assert _mean("hard", lambda _email: "") == 0.0


def test_witness_replies_score_well_on_every_email():
    for task_id in ("easy", "medium", "hard", "indic_fintech"):
        for email in get_emails_for_task(task_id):
            score = grade_response(email["reference_response"], email["ground_truth"])
            assert score >= 0.8, f"{email['id']} witness scored {score:.3f}"


def test_heldout_witnesses_also_satisfy_the_rubric():
    from server.data import load_indic_heldout

    for email in load_indic_heldout():
        score = grade_response(email["reference_response"], email["ground_truth"])
        assert score >= 0.8, email["id"]


def test_empathy_is_a_small_bonus_not_a_fifth_of_the_score():
    email = get_emails_for_task("hard")[0]
    base = email["reference_response"]
    # The witness already contains an empathy marker. A copy with the marker
    # stripped should not lose more than the bonus plus a little matching noise.
    stripped = base.replace("I'm sorry", "Note").replace("sorry", "note")
    delta = grade_response(base, email["ground_truth"]) - grade_response(stripped, email["ground_truth"])
    assert delta <= EMPATHY_BONUS + 0.02


def test_priority_partial_credit_is_unchanged():
    assert grade_priority("high", "urgent") == 0.5
    assert grade_priority("low", "urgent") == -0.15
    assert grade_priority("low", "high") == 0.0
    assert sum(TASKS["hard"].model_dump()[name] for name in (
        "category_weight", "priority_weight", "routing_weight", "response_weight"
    )) == 1.0
