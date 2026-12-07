"""Task weights.

Easy and medium do not grade the reply, matching the hackathon tasks.
Hard still gives the reply half the score, so the before/after grader
comparison on that task is about the scorer, not a quiet weight change.
indic_fintech gives routing as much weight as category, because on that
task the queue is not a rename of the category.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models import TaskConfig
from server.data import email_count

TASKS = {
    "easy": TaskConfig(
        task_id="easy",
        difficulty="easy",
        num_emails=email_count("easy"),
        require_response=False,
        description="Classify 5 clear-cut English support emails by category.",
        category_weight=1.0,
        priority_weight=0.0,
        routing_weight=0.0,
        response_weight=0.0,
    ),
    "medium": TaskConfig(
        task_id="medium",
        difficulty="medium",
        num_emails=email_count("medium"),
        require_response=False,
        description=(
            "Triage 10 English emails: category, priority, and department. "
            "The reply is not graded."
        ),
        category_weight=0.4,
        priority_weight=0.3,
        routing_weight=0.3,
        response_weight=0.0,
    ),
    "hard": TaskConfig(
        task_id="hard",
        difficulty="hard",
        num_emails=email_count("hard"),
        require_response=True,
        description=(
            "Full triage of 15 English emails, including a drafted reply. "
            "Reply quality is half the score."
        ),
        category_weight=0.20,
        priority_weight=0.15,
        routing_weight=0.15,
        response_weight=0.50,
    ),
    "indic_fintech": TaskConfig(
        task_id="indic_fintech",
        difficulty="hard",
        num_emails=email_count("indic_fintech"),
        require_response=True,
        description=(
            "Indian fintech support mail: Hinglish, some Hindi, policy routing "
            "that is not a copy of the category, and a drafted reply."
        ),
        category_weight=0.25,
        priority_weight=0.20,
        routing_weight=0.25,
        response_weight=0.30,
    ),
}
