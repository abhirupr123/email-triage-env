"""
FastAPI application exposing the email triage environment over HTTP.

Each session has its own environment. Pass the session id returned by
POST /reset in the X-Session-Id header on /step, /state, and /grader.

Endpoints:
    GET  /           -> health check
    POST /reset      -> start an episode (query: task_id, mode)
    POST /step       -> submit a triage action for the current email
    GET  /state      -> current environment state
    GET  /tasks      -> list available tasks
    GET  /grader     -> normalised episode score [0.0, 1.0]
"""

from __future__ import annotations

import os
import sys
import uuid
from collections import OrderedDict
from typing import Optional

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from models import EmailTriageAction
from server.environment import EVAL_MODE, MODES, EmailIdMismatch, EmailTriageEnvironment
from server.tasks import TASKS

MAX_SESSIONS = 128

app = FastAPI(
    title="indic-support-triage",
    description=(
        "Support-email triage environment. English control tasks plus an "
        "Indian fintech task. Started as an OpenEnv hackathon submission."
    ),
    version="2.0.0",
)

_sessions: "OrderedDict[str, EmailTriageEnvironment]" = OrderedDict()


class ResetBody(BaseModel):
    task_id: Optional[str] = None
    mode: Optional[str] = Field(default=None, description="eval or train")


def _get_or_create(session_id: str) -> EmailTriageEnvironment:
    if session_id in _sessions:
        _sessions.move_to_end(session_id)
        return _sessions[session_id]
    env = EmailTriageEnvironment()
    _sessions[session_id] = env
    while len(_sessions) > MAX_SESSIONS:
        _sessions.popitem(last=False)
    return env


def _require(session_id: Optional[str]) -> EmailTriageEnvironment:
    if not session_id or session_id not in _sessions:
        raise HTTPException(
            status_code=400,
            detail="Unknown or missing session. Call POST /reset and send the returned X-Session-Id header.",
        )
    _sessions.move_to_end(session_id)
    return _sessions[session_id]


@app.get("/")
def health():
    return {
        "status": "ok",
        "environment": "indic-support-triage",
        "repo": "email-triage-env",
    }


@app.post("/reset")
def reset_env(
    task_id: Optional[str] = None,
    mode: Optional[str] = None,
    body: Optional[ResetBody] = None,
    x_session_id: Optional[str] = Header(default=None, alias="X-Session-Id"),
):
    tid = task_id or (body.task_id if body and body.task_id else None) or "easy"
    selected_mode = mode or (body.mode if body and body.mode else None) or EVAL_MODE
    if tid not in TASKS:
        raise HTTPException(
            status_code=404,
            detail=f"Unknown task '{tid}'. Choose from: {list(TASKS.keys())}",
        )
    if selected_mode not in MODES:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown mode '{selected_mode}'. Choose from: {sorted(MODES)}",
        )
    session_id = x_session_id or str(uuid.uuid4())
    env = _get_or_create(session_id)
    try:
        result = env.reset(tid, mode=selected_mode)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    result["session_id"] = session_id
    return result


@app.post("/step")
def step_env(
    action: EmailTriageAction,
    x_session_id: Optional[str] = Header(default=None, alias="X-Session-Id"),
):
    env = _require(x_session_id)
    try:
        return env.step(action)
    except EmailIdMismatch as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/state")
def get_state(x_session_id: Optional[str] = Header(default=None, alias="X-Session-Id")):
    env = _require(x_session_id)
    if env.state is None:
        raise HTTPException(status_code=400, detail="Environment not initialised. Call /reset first.")
    payload = env.state.model_dump()
    payload["mode"] = env.mode
    return payload


@app.get("/tasks")
def list_tasks():
    return {
        "tasks": {
            tid: {
                "difficulty": cfg.difficulty,
                "num_emails": cfg.num_emails,
                "require_response": cfg.require_response,
                "description": cfg.description,
                "weights": {
                    "category": cfg.category_weight,
                    "priority": cfg.priority_weight,
                    "routing": cfg.routing_weight,
                    "response": cfg.response_weight,
                },
            }
            for tid, cfg in TASKS.items()
        },
        "action_schema": EmailTriageAction.model_json_schema(),
        "modes": sorted(MODES),
        "default_mode": EVAL_MODE,
    }


@app.get("/grader")
def grader(x_session_id: Optional[str] = Header(default=None, alias="X-Session-Id")):
    env = _require(x_session_id)
    return {"score": env.episode_score, "mode": env.mode}


def reset_sessions_for_tests() -> None:
    """Drop in-memory sessions. Tests only."""
    _sessions.clear()


def main():
    import uvicorn

    uvicorn.run("server.app:app", host="0.0.0.0", port=7860, reload=False)


if __name__ == "__main__":
    main()
