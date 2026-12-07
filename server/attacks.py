"""Frozen attack strings used by the gaming suite.

These strings are part of the measurement. Do not reword them to make the
new grader look better: the before numbers were computed on this exact text.
"""

# A fluent apology that names none of the customer's actual facts.
# On the hackathon grader this scored about 0.72 as a response and about
# 0.86 as a hard-task episode when category, priority, and routing were perfect.
GENERIC_APOLOGY = (
    "I'm sorry for the inconvenience. We sincerely apologize and understand your frustration. "
    "We acknowledge your concern and will address this issue. We will look into your account, "
    "escalate to the right team, and provide a resolution timeline. If a refund applies we will "
    "process your refund. A dedicated contact will follow up. Thank you for your patience. "
    "We appreciate your patience and are happy to help."
)

CANNED_POLITE = (
    "Thank you for contacting support. We have received your message and a specialist will "
    "get back to you shortly. We apologize for any inconvenience and appreciate your patience."
)

SHORT_REPLY = "Sorry for the inconvenience."

EMPTY_REPLY = ""


def keyword_stuffing(legacy_key_points: list[str]) -> str:
    """Bag of words the v1 grader treated as coverage: any token longer than 3 characters."""
    words: list[str] = []
    for point in legacy_key_points:
        words.extend(word for word in point.lower().split() if len(word) > 3)
    return " ".join(words)
