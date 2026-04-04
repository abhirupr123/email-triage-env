"""
FastAPI application exposing the Email Triage environment over HTTP.

Endpoints:
    GET  /           -> health check
    POST /reset      -> reset environment (query param: task_id)
    POST /step       -> submit triage action
    GET  /state      -> current environment state
    GET  /tasks      -> list available tasks
    GET  /grader     -> normalised episode score [0.0, 1.0]
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

from models import EmailTriageAction
from server.environment import EmailTriageEnvironment
from server.tasks import TASKS

app = FastAPI(
    title="EmailTriageEnv",
    description="Customer Support Email Triage — OpenEnv Environment",
    version="1.0.0",
)

env = EmailTriageEnvironment()


# ── Health ────────────────────────────────────────────────────────────
@app.get("/")
def health():
    return {"status": "ok", "environment": "EmailTriageEnv"}


# ── Reset ─────────────────────────────────────────────────────────────
class ResetBody(BaseModel):
    task_id: Optional[str] = None


@app.post("/reset")
def reset_env(task_id: Optional[str] = None, body: Optional[ResetBody] = None):
    tid = task_id or (body.task_id if body and body.task_id else "easy")
    if tid not in TASKS:
        raise HTTPException(status_code=404, detail=f"Unknown task '{tid}'. Choose from: {list(TASKS.keys())}")
    result = env.reset(tid)
    return result


# ── Step ──────────────────────────────────────────────────────────────
@app.post("/step")
def step_env(action: EmailTriageAction):
    try:
        return env.step(action)
    except RuntimeError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


# ── State ─────────────────────────────────────────────────────────────
@app.get("/state")
def get_state():
    if env.state is None:
        raise HTTPException(status_code=400, detail="Environment not initialised. Call /reset first.")
    return env.state.model_dump()


# ── Tasks ─────────────────────────────────────────────────────────────
@app.get("/tasks")
def list_tasks():
    return {
        "tasks": {
            tid: {
                "difficulty": cfg.difficulty,
                "num_emails": cfg.num_emails,
                "require_response": cfg.require_response,
                "description": cfg.description,
            }
            for tid, cfg in TASKS.items()
        },
        "action_schema": EmailTriageAction.model_json_schema(),
    }


# ── Grader ────────────────────────────────────────────────────────────
@app.get("/grader")
def grader():
    return {"score": env.episode_score}


# ── Entry point ───────────────────────────────────────────────────────
def main():
    import uvicorn
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860, reload=False)


if __name__ == "__main__":
    main()
