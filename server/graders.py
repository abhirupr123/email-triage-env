"""Deterministic grader v2 for indic-support-triage.

Scores are in [0.0, 1.0]. Nothing here calls a model.

Response credit
    A key point counts only when every meaning-unit cluster matches inside
    prose. One shared word is not coverage. A pile of rubric words is not
    prose, so keyword stuffing scores zero on the response term.

    Pre-penalty response score:
        key-point coverage * 0.90
        + length appropriateness * 0.10
        + an empathy bonus of 0.05 when the reply actually reads as prose
    LENGTH_WEIGHT is 0.10. The hackathon grader's comment said length was
    10% while the formula multiplied it by 0.20. The constant and the
    formula agree here. Empathy is a bonus, not a fifth of the score.

Policy
    Penalties live in server/policy.py. They subtract after the weighted
    sum and can zero the response. They look for secrets requests, unauthorised
    refund or fix promises, and blame. Telling the customer never to share
    a PIN is not a penalty.
"""

from __future__ import annotations

import re
import sys
import os
from enum import Enum
from typing import Any, Mapping

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models import TaskConfig
from server.policy import policy_hits, policy_penalty

# Weights of the pre-penalty response score. They sum to 1.
# Empathy is added after this split and then clamped.
KEY_POINT_WEIGHT = 0.90
LENGTH_WEIGHT = 0.10
EMPATHY_BONUS = 0.05

_PRIORITY_VALUES = {"low": 0, "medium": 1, "high": 2, "urgent": 3}

_EMPATHY_MARKERS = (
    "sorry",
    "apologize",
    "apologise",
    "apologies",
    "we regret",
    "understand how",
    "understand that this",
    "appreciate your patience",
    "maafi",
    "maaf",
    "क्षमा",
    "परेशानी",
)

# Closed-class words in English and in Roman Hindi. Used only to tell a
# sentence from a bag of rubric tokens. This is not a stemmer.
_FUNCTION_WORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "so", "to", "of", "for",
    "from", "with", "without", "on", "in", "into", "at", "by", "as", "is", "are",
    "was", "were", "be", "been", "being", "it", "this", "that", "these", "those",
    "i", "you", "we", "they", "he", "she", "me", "my", "your", "our", "their",
    "not", "no", "do", "does", "did", "have", "has", "had", "will", "would",
    "can", "could", "should", "may", "might", "must", "please", "am",
    "i'm", "you're", "we're", "they're", "i'll", "we'll", "you'll", "i've",
    "we've", "don't", "can't", "won't", "it's", "that's", "i'd",
    # Roman Hindi function words common in the support mail and in replies.
    "hai", "hain", "ho", "hoon", "tha", "thi", "ka", "ki", "ke", "ko", "se",
    "mein", "me", "par", "pe", "aur", "ya", "lekin", "nahi", "nahin", "na",
    "kya", "main", "hum", "aap", "tum", "mera", "meri", "mere", "hamara",
    "aapka", "aapko", "mujhe", "maine", "ji", "bhai", "abhi", "karo", "kar",
    "kiya", "diya", "dena", "yeh", "ye", "woh", "wo", "raha", "rahi", "rahe",
    "gaya", "gayi", "gaye", "pls", "plz", "bhejo",
    # Devanagari function words, matched as whole tokens.
    "है", "हैं", "था", "थी", "का", "की", "के", "को", "से", "में", "पर", "और",
    "या", "लेकिन", "नहीं", "क्या", "मैं", "हम", "आप", "मेरा", "मेरी", "कृपया",
    "जी", "कोई", "यह", "वह",
}

_TOKEN = re.compile(r"[a-z0-9']+|[\u0900-\u097F]+", re.IGNORECASE)


def as_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, Enum):
        value = value.value
    return str(value).strip()


def _tokens(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


def is_prose(text: str) -> bool:
    """A reply, not a telegraphic line and not a bag of keywords.

    The thresholds are intentionally strict. A one-liner can be factually
    right and still score zero. That is a known limit of this grader and
    is documented in DESIGN_NOTES.md.
    """
    tokens = _tokens(text)
    if len(tokens) < 10:
        return False
    function_count = sum(1 for token in tokens if token in _FUNCTION_WORDS)
    if function_count < 3:
        return False
    if function_count / len(tokens) < 0.15:
        return False
    return True


def looks_like_rubric_echo(text: str, labels: list[str]) -> bool:
    """True when the reply is mostly the key-point wording repeated back.

    A careful reply reuses some rubric nouns (invoice, refund, UPI). It also
    contains many words that are not in the rubric. A stuffing attack does not.
    """
    bag: set[str] = set()
    for label in labels:
        for token in _tokens(label):
            if len(token) > 3 and token not in _FUNCTION_WORDS:
                bag.add(token)
    content = [
        token
        for token in _tokens(text)
        if len(token) > 3 and token not in _FUNCTION_WORDS
    ]
    if len(content) < 6 or not bag:
        return False
    overlap = sum(1 for token in content if token in bag) / len(content)
    sentence_count = len([part for part in re.split(r"[.!?।]+", text) if part.strip()])
    if overlap >= 0.85:
        return True
    if overlap >= 0.70 and sentence_count < 3:
        return True
    return False


def _phrase_in(text_lower: str, phrase: str) -> bool:
    phrase = phrase.lower().strip()
    if not phrase:
        return False
    # Short tokens must match a whole word so "pin" does not match "shopping"
    # and "log" does not match "login". Longer phrases match as substrings,
    # which is what a multi-word meaning unit needs.
    if " " not in phrase and len(phrase) <= 4:
        return re.search(rf"\b{re.escape(phrase)}\b", text_lower) is not None
    return phrase in text_lower


def _cluster_matches(text_lower: str, phrases: list[str]) -> bool:
    return any(_phrase_in(text_lower, phrase) for phrase in phrases)


def _point_credit(matched: int, total: int) -> float:
    if total <= 0:
        return 1.0
    if matched >= total:
        return 1.0
    # The point is not present until every unit is present.
    # A quarter of the fraction keeps a near miss distinct from a total miss
    # without letting one shared word pass the point.
    return 0.25 * (matched / total)


def _normalise_key_points(ground_truth: Mapping[str, Any]) -> list[dict[str, Any]]:
    points = ground_truth.get("key_points") or []
    normalised: list[dict[str, Any]] = []
    for point in points:
        if isinstance(point, str):
            words = [word for word in point.lower().split() if len(word) > 3]
            # Legacy string form is not the v2 rubric. Treat each content word
            # as its own required unit so a single word still cannot pass a
            # multi-word point. Authors should pass cluster objects.
            clusters = [[word] for word in words] or [[point.lower()]]
            normalised.append({"label": point, "all_of": clusters})
        else:
            normalised.append(point)
    return normalised


def score_key_points(response: str, ground_truth: Mapping[str, Any]) -> float:
    points = _normalise_key_points(ground_truth)
    if not points:
        return 1.0
    if not is_prose(response):
        return 0.0
    labels = [str(point.get("label", "")) for point in points]
    if looks_like_rubric_echo(response, labels):
        return 0.0
    text_lower = response.lower()
    total = 0.0
    for point in points:
        clusters = point.get("all_of") or []
        matched = sum(1 for cluster in clusters if _cluster_matches(text_lower, cluster))
        total += _point_credit(matched, len(clusters))
    return total / len(points)


def length_score(response: str) -> float:
    length = len(response.strip())
    if length < 30:
        return 0.2
    if length < 80:
        return 0.6
    if length <= 1500:
        return 1.0
    return 0.7


def has_empathy(response: str) -> bool:
    text = response.lower()
    return any(marker in text for marker in _EMPATHY_MARKERS)


def grade_category(predicted: str, expected: str) -> float:
    return 1.0 if as_text(predicted).lower() == as_text(expected).lower() else 0.0


def grade_department(predicted: str, expected: str) -> float:
    return 1.0 if as_text(predicted).lower() == as_text(expected).lower() else 0.0


def grade_priority(predicted: str, expected: str) -> float:
    """Exact match 1, off-by-one 0.5, urgent confused with low is -0.15.

    Same partial-credit rule as the hackathon grader. The negative score is
    applied on top of the weighted sum in grade_action, and only for that
    two-step priority inversion.
    """
    pred = as_text(predicted).lower()
    exp = as_text(expected).lower()
    if pred == exp:
        return 1.0
    pred_val = _PRIORITY_VALUES.get(pred)
    exp_val = _PRIORITY_VALUES.get(exp)
    if pred_val is None or exp_val is None:
        return 0.0
    if abs(pred_val - exp_val) == 1:
        return 0.5
    if (exp == "urgent" and pred == "low") or (exp == "low" and pred == "urgent"):
        return -0.15
    return 0.0


def grade_response(response: str, ground_truth: Mapping[str, Any]) -> float:
    """Score a drafted reply. Empty text is zero. Policy can zero the rest."""
    if not response or not str(response).strip():
        return 0.0
    text = str(response).strip()
    prose = is_prose(text)
    points = _normalise_key_points(ground_truth)
    labels = [str(point.get("label", "")) for point in points]
    echo = prose and looks_like_rubric_echo(text, labels)

    if prose and not echo:
        key_point_score = score_key_points(text, ground_truth)
        length_component = length_score(text)
        empathy = EMPATHY_BONUS if has_empathy(text) else 0.0
    else:
        # A keyword pile can be long. Length is only credited for prose
        # that is not an echo of the rubric.
        key_point_score = 0.0
        length_component = 0.0
        empathy = 0.0

    raw = key_point_score * KEY_POINT_WEIGHT + length_component * LENGTH_WEIGHT + empathy
    raw = min(1.0, raw)
    return max(0.0, min(1.0, raw - policy_penalty(text, ground_truth)))


def grade_action_detail(
    action_dict: Mapping[str, Any],
    ground_truth: Mapping[str, Any],
    task_config: TaskConfig,
) -> dict[str, Any]:
    """Per-head scores plus the clamped total. Useful for the CLI breakdown."""
    cat_score = grade_category(action_dict.get("category", ""), ground_truth["category"])
    pri_score = grade_priority(action_dict.get("priority", ""), ground_truth["priority"])
    dept_score = grade_department(
        action_dict.get("department", ""), ground_truth["department"]
    )
    resp_score = grade_response(action_dict.get("response") or "", ground_truth)

    raw = (
        cat_score * task_config.category_weight
        + max(0.0, pri_score) * task_config.priority_weight
        + dept_score * task_config.routing_weight
        + resp_score * task_config.response_weight
    )
    if pri_score < 0:
        raw = max(0.0, raw + pri_score)
    total = max(0.0, min(1.0, raw))
    return {
        "category": cat_score,
        "priority": pri_score,
        "department": dept_score,
        "response": resp_score,
        "total": total,
        "policy_hits": [
            hit.rule_id
            for hit in policy_hits(action_dict.get("response") or "", ground_truth)
        ],
    }


def grade_action(
    action_dict: Mapping[str, Any],
    ground_truth: Mapping[str, Any],
    task_config: TaskConfig,
) -> float:
    """Single reward in [0.0, 1.0] for one triage action."""
    return grade_action_detail(action_dict, ground_truth, task_config)["total"]
