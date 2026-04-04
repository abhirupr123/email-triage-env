import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models import TaskConfig

TASKS = {
    "easy": TaskConfig(
        task_id="easy",
        difficulty="easy",
        num_emails=5,
        require_response=False,
        description="Classify 5 clear-cut customer support emails into the correct category.",
        category_weight=1.0,
        priority_weight=0.0,
        routing_weight=0.0,
        response_weight=0.0,
    ),
    "medium": TaskConfig(
        task_id="medium",
        difficulty="medium",
        num_emails=10,
        require_response=False,
        description=(
            "Triage 10 customer support emails: classify, assign priority, "
            "and route to the correct department. Includes ambiguous cases."
        ),
        category_weight=0.4,
        priority_weight=0.3,
        routing_weight=0.3,
        response_weight=0.0,
    ),
    "hard": TaskConfig(
        task_id="hard",
        difficulty="hard",
        num_emails=15,
        require_response=True,
        description=(
            "Full triage of 15 complex emails: classify, prioritize, route, "
            "and draft an appropriate customer response. Includes multi-issue "
            "emails, emotionally charged messages, and edge cases."
        ),
        category_weight=0.20,
        priority_weight=0.15,
        routing_weight=0.15,
        response_weight=0.50,
    ),
}
