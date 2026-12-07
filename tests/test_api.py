"""HTTP session isolation, eval-mode feedback, and action validation."""

import pytest
from fastapi.testclient import TestClient

from server.app import app, reset_sessions_for_tests


@pytest.fixture()
def client():
    reset_sessions_for_tests()
    with TestClient(app) as test_client:
        yield test_client
    reset_sessions_for_tests()


def _reset(client, task_id="easy", mode="eval", session_id=None):
    headers = {"X-Session-Id": session_id} if session_id else {}
    response = client.post("/reset", params={"task_id": task_id, "mode": mode}, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()


def _action(email_id, **overrides):
    payload = {
        "email_id": email_id,
        "category": "billing",
        "priority": "low",
        "department": "billing_dept",
        "response": "Thanks, I have logged this.",
    }
    payload.update(overrides)
    return payload


def test_step_requires_a_session(client):
    response = client.post("/step", json=_action("email_001"))
    assert response.status_code == 400


def test_invalid_category_is_rejected(client):
    body = _reset(client)
    session = body["session_id"]
    response = client.post(
        "/step",
        headers={"X-Session-Id": session},
        json=_action(body["observation"]["email_id"], category="not-a-real-category"),
    )
    assert response.status_code == 422


def test_email_id_mismatch_does_not_advance(client):
    body = _reset(client)
    session = body["session_id"]
    headers = {"X-Session-Id": session}
    response = client.post("/step", headers=headers, json=_action("email_999"))
    assert response.status_code == 400
    state = client.get("/state", headers=headers).json()
    assert state["step_count"] == 0
    assert state["emails_processed"] == 0


def test_eval_feedback_hides_gold_and_train_shows_it(client):
    eval_body = _reset(client, mode="eval")
    session = eval_body["session_id"]
    headers = {"X-Session-Id": session}
    # email_001 is billing / low / billing_dept. Submit the opposite.
    response = client.post(
        "/step",
        headers=headers,
        json=_action(
            eval_body["observation"]["email_id"],
            category="technical",
            priority="urgent",
            department="product_team",
        ),
    )
    feedback = response.json()["observation"]["feedback"]
    assert "expected" not in feedback
    assert "billing_dept" not in feedback
    assert "billing" not in feedback
    assert "Category: incorrect" in feedback
    assert response.json()["observation"]["mode"] == "eval"
    assert "ground_truth" not in response.json()["observation"]
    assert "reference_response" not in response.json()["observation"]

    train_body = _reset(client, mode="train", session_id="train-session")
    train_headers = {"X-Session-Id": train_body["session_id"]}
    train_response = client.post(
        "/step",
        headers=train_headers,
        json=_action(
            train_body["observation"]["email_id"],
            category="technical",
            priority="urgent",
            department="product_team",
        ),
    )
    train_feedback = train_response.json()["observation"]["feedback"]
    assert "expected billing" in train_feedback
    assert "expected billing_dept" in train_feedback


def test_sessions_do_not_share_a_queue(client):
    easy = _reset(client, task_id="easy", session_id="session-easy")
    hard = _reset(client, task_id="hard", session_id="session-hard")
    assert easy["observation"]["email_id"] == "email_001"
    assert hard["observation"]["email_id"] == "email_016"
    client.post(
        "/step",
        headers={"X-Session-Id": "session-easy"},
        json=_action("email_001"),
    )
    hard_state = client.get("/state", headers={"X-Session-Id": "session-hard"}).json()
    easy_state = client.get("/state", headers={"X-Session-Id": "session-easy"}).json()
    assert hard_state["step_count"] == 0
    assert easy_state["step_count"] == 1
    assert hard_state["task_id"] == "hard"
    assert easy_state["task_id"] == "easy"


def test_indic_task_is_listed(client):
    tasks = client.get("/tasks").json()["tasks"]
    assert tasks["indic_fintech"]["num_emails"] == 60
    assert tasks["hard"]["num_emails"] == 15
    assert "eval" in client.get("/tasks").json()["modes"]
