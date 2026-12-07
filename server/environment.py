"""
Core environment: episode lifecycle, per-episode state, and reward.

One instance is one session. The HTTP layer in server/app.py keeps a map of
them. There is no process-wide singleton.

`mode` controls feedback:
  - eval (default): says whether category, priority, and routing were correct,
    and does not name the gold label.
  - train: includes the gold label so a training loop can debug. Do not use
    this for reported numbers. The reward scalar is returned in both modes;
    it is a score, not the label.
"""

from __future__ import annotations

import os
import sys
import uuid
from typing import Any, Dict, List, Optional

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models import (
    EmailTriageAction,
    EmailTriageObservation,
    EnvState,
    ResetResult,
    StepResult,
    TaskConfig,
)
from server.data import get_emails_for_task
from server.graders import as_text, grade_action
from server.tasks import TASKS

EVAL_MODE = "eval"
TRAIN_MODE = "train"
MODES = {EVAL_MODE, TRAIN_MODE}


class EmailIdMismatch(ValueError):
    """The action names a different email from the one currently shown."""


class EmailTriageEnvironment:
    """Stateful email-triage episode."""

    def __init__(self) -> None:
        self._state: Optional[EnvState] = None
        self._task_config: Optional[TaskConfig] = None
        self._emails: List[Dict[str, Any]] = []
        self._current_index: int = 0
        self._rewards: List[float] = []
        self._last_feedback: Optional[str] = None
        self._mode: str = EVAL_MODE

    def reset(
        self,
        task_id: str = "easy",
        mode: str = EVAL_MODE,
        episode_id: Optional[str] = None,
    ) -> dict:
        if task_id not in TASKS:
            raise ValueError(
                f"Unknown task_id '{task_id}'. Choose from: {list(TASKS.keys())}"
            )
        if mode not in MODES:
            raise ValueError(f"Unknown mode '{mode}'. Choose from: {sorted(MODES)}")

        self._mode = mode
        self._task_config = TASKS[task_id]
        self._emails = get_emails_for_task(task_id)
        self._current_index = 0
        self._rewards = []
        self._last_feedback = None

        self._state = EnvState(
            episode_id=episode_id or str(uuid.uuid4()),
            task_id=task_id,
            step_count=0,
            emails_processed=0,
            total_emails=len(self._emails),
            cumulative_reward=0.0,
            correct_categories=0,
            correct_priorities=0,
            correct_routings=0,
        )

        obs = self._build_observation(feedback=None, reward=None, done=False)
        result = ResetResult(
            observation=obs.model_dump(), reward=None, done=False
        ).model_dump()
        result["mode"] = self._mode
        return result

    def step(self, action: EmailTriageAction) -> dict:
        if self._state is None or self._task_config is None:
            raise RuntimeError("Environment not initialised. Call reset() first.")
        if self._current_index >= len(self._emails):
            raise RuntimeError("Episode already finished.")

        email = self._emails[self._current_index]
        submitted = as_text(action.email_id)
        if submitted != email["id"]:
            raise EmailIdMismatch(
                f"email_id '{submitted}' does not match the current email '{email['id']}'. "
                "The episode was not advanced."
            )

        gt = email["ground_truth"]
        action_dict = {
            "category": as_text(action.category),
            "priority": as_text(action.priority),
            "department": as_text(action.department),
            "response": action.response or "",
        }
        reward = grade_action(action_dict, gt, self._task_config)

        if action_dict["category"].lower() == gt["category"]:
            self._state.correct_categories += 1
        if action_dict["priority"].lower() == gt["priority"]:
            self._state.correct_priorities += 1
        if action_dict["department"].lower() == gt["department"]:
            self._state.correct_routings += 1

        self._rewards.append(reward)
        self._state.cumulative_reward += reward
        self._state.emails_processed += 1
        self._state.step_count += 1
        self._current_index += 1

        done = self._current_index >= len(self._emails)
        feedback = self._build_feedback(action_dict, gt, reward)
        self._last_feedback = feedback

        obs = self._build_observation(feedback=feedback, reward=reward, done=done)
        info = {
            "emails_processed": self._state.emails_processed,
            "cumulative_reward": round(self._state.cumulative_reward, 4),
            "episode_score": self.episode_score,
            "mode": self._mode,
        }
        return StepResult(
            observation=obs.model_dump(),
            reward=round(reward, 4),
            done=done,
            info=info,
        ).model_dump()

    @property
    def state(self) -> Optional[EnvState]:
        return self._state

    @property
    def mode(self) -> str:
        return self._mode

    @property
    def episode_score(self) -> float:
        if not self._rewards:
            return 0.0
        return round(max(0.0, min(1.0, sum(self._rewards) / len(self._rewards))), 4)

    @property
    def rewards(self) -> List[float]:
        return list(self._rewards)

    def _build_observation(
        self,
        feedback: Optional[str],
        reward: Optional[float],
        done: bool,
    ) -> EmailTriageObservation:
        step = self._state.step_count if self._state else 0
        task_id = self._state.task_id if self._state else ""
        require_response = (
            self._task_config.require_response if self._task_config else False
        )
        reward_out = round(reward, 4) if reward is not None else None

        if done or self._current_index >= len(self._emails):
            return EmailTriageObservation(
                email_id="",
                subject="",
                body="Episode complete." if done else "",
                sender="",
                timestamp="",
                pending_count=0,
                step=step,
                task_id=task_id or "",
                require_response=require_response,
                feedback=feedback,
                mode=self._mode,
                done=True,
                reward=reward_out,
            )

        email = self._emails[self._current_index]
        remaining = len(self._emails) - self._current_index - 1
        return EmailTriageObservation(
            email_id=email["id"],
            subject=email["subject"],
            body=email["body"],
            sender=email["sender"],
            timestamp=email["timestamp"],
            pending_count=remaining,
            step=step,
            task_id=task_id or "",
            require_response=require_response,
            feedback=feedback,
            mode=self._mode,
            done=False,
            reward=reward_out,
        )

    def _build_feedback(self, action: dict, gt: dict, reward: float) -> str:
        parts = [f"Reward: {reward:.2f}"]
        parts.append(self._field_feedback("Category", action["category"], gt["category"]))
        parts.append(self._field_feedback("Priority", action["priority"], gt["priority"]))
        parts.append(self._field_feedback("Routing", action["department"], gt["department"]))
        return " | ".join(parts)

    def _field_feedback(self, name: str, predicted: str, gold: str) -> str:
        if predicted.lower() == gold.lower():
            return f"{name}: correct"
        if self._mode == TRAIN_MODE:
            return f"{name}: incorrect (expected {gold})"
        return f"{name}: incorrect"
