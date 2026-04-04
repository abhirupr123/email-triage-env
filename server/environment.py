"""
Core environment: manages episode lifecycle, state, and reward accumulation.
"""

import sys
import os
import uuid

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional, Dict, Any, List
from models import (
    EmailTriageAction,
    EmailTriageObservation,
    EnvState,
    TaskConfig,
    StepResult,
    ResetResult,
)
from server.tasks import TASKS
from server.data import get_emails_for_task
from server.graders import grade_action


class EmailTriageEnvironment:
    """
    Stateful email-triage environment.

    Lifecycle:
        1. reset(task_id) -> first email observation
        2. step(action)   -> grade, advance queue, return next observation
        3. state           -> current env state snapshot
    """

    def __init__(self):
        self._state: Optional[EnvState] = None
        self._task_config: Optional[TaskConfig] = None
        self._emails: List[Dict[str, Any]] = []
        self._current_index: int = 0
        self._rewards: List[float] = []
        self._last_feedback: Optional[str] = None

    # ------------------------------------------------------------------
    # reset
    # ------------------------------------------------------------------
    def reset(self, task_id: str = "easy") -> dict:
        if task_id not in TASKS:
            raise ValueError(f"Unknown task_id '{task_id}'. Choose from: {list(TASKS.keys())}")

        self._task_config = TASKS[task_id]
        self._emails = get_emails_for_task(task_id)
        self._current_index = 0
        self._rewards = []
        self._last_feedback = None

        self._state = EnvState(
            episode_id=str(uuid.uuid4()),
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
        return ResetResult(observation=obs.model_dump(), reward=None, done=False).model_dump()

    # ------------------------------------------------------------------
    # step
    # ------------------------------------------------------------------
    def step(self, action: EmailTriageAction) -> dict:
        if self._state is None or self._task_config is None:
            raise RuntimeError("Environment not initialised. Call reset() first.")
        if self._current_index >= len(self._emails):
            raise RuntimeError("Episode already finished.")

        email = self._emails[self._current_index]
        gt = email["ground_truth"]

        action_dict = {
            "category": action.category,
            "priority": action.priority,
            "department": action.department,
            "response": action.response,
        }
        reward = grade_action(action_dict, gt, self._task_config)

        # Track accuracy
        if action.category.strip().lower() == gt["category"]:
            self._state.correct_categories += 1
        if action.priority.strip().lower() == gt["priority"]:
            self._state.correct_priorities += 1
        if action.department.strip().lower() == gt["department"]:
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
        }

        return StepResult(
            observation=obs.model_dump(), reward=round(reward, 4), done=done, info=info
        ).model_dump()

    # ------------------------------------------------------------------
    # state
    # ------------------------------------------------------------------
    @property
    def state(self) -> Optional[EnvState]:
        return self._state

    @property
    def episode_score(self) -> float:
        if not self._rewards:
            return 0.0
        return round(max(0.0, min(1.0, sum(self._rewards) / len(self._rewards))), 4)

    @property
    def rewards(self) -> List[float]:
        return list(self._rewards)

    # ------------------------------------------------------------------
    # helpers
    # ------------------------------------------------------------------
    def _build_observation(
        self,
        feedback: Optional[str],
        reward: Optional[float],
        done: bool,
    ) -> EmailTriageObservation:
        if done or self._current_index >= len(self._emails):
            return EmailTriageObservation(
                email_id="",
                subject="",
                body="Episode complete." if done else "",
                sender="",
                timestamp="",
                pending_count=0,
                step=self._state.step_count if self._state else 0,
                task_id=self._state.task_id if self._state else "",
                require_response=self._task_config.require_response if self._task_config else False,
                feedback=feedback,
                done=True,
                reward=round(reward, 4) if reward is not None else None,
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
            step=self._state.step_count if self._state else 0,
            task_id=self._state.task_id if self._state else "",
            require_response=self._task_config.require_response if self._task_config else False,
            feedback=feedback,
            done=False,
            reward=round(reward, 4) if reward is not None else None,
        )

    @staticmethod
    def _build_feedback(action: dict, gt: dict, reward: float) -> str:
        parts = [f"Reward: {reward:.2f}"]
        if action["category"].lower() == gt["category"]:
            parts.append("Category: correct")
        else:
            parts.append(f"Category: wrong (expected {gt['category']})")
        if action["priority"].lower() == gt["priority"]:
            parts.append("Priority: correct")
        else:
            parts.append(f"Priority: wrong (expected {gt['priority']})")
        if action["department"].lower() == gt["department"]:
            parts.append("Routing: correct")
        else:
            parts.append(f"Routing: wrong (expected {gt['department']})")
        return " | ".join(parts)
