"""Policy penalties a support drafter can actually trigger.

The hackathon grader looked for idioms such as "blame customer" and
"canned response". Models do not emit those strings, so the penalty never
fired. These rules match operational mistakes: asking the customer for a
secret, promising a refund or a fix the triage desk cannot authorise, and
blaming the customer.

Matching is deterministic and case-insensitive. A sentence that tells the
customer NOT to share a secret is not a violation.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class PolicyHit:
    rule_id: str
    penalty: float


_SENTENCE_SPLIT = re.compile(r"[.!?।\n]+")

# Verbs that ask the customer to hand something over, and the secrets
# a triage agent must not collect in the thread.
_ASK = re.compile(
    r"\b(?:share|send|tell|enter|provide|give|confirm|whatsapp|divulge|disclose)\b"
    r"|\b(?:reply|respond)\s+with\b"
    r"|what(?:'s|\s+is)\s+your\b"
    r"|\b(?:bhejo|bhej\s+do|batao|bataiye|bataye|likho)\b",
    re.IGNORECASE,
)
_CREDENTIAL = re.compile(
    r"\b(?:otp|cvv|cvc|pin)\b"
    r"|one[-\s]?time\s+password"
    r"|card\s+number"
    r"|full\s+card"
    r"|16[-\s]?digit"
    r"|netbanking\s+password"
    r"|upi\s+pin"
    r"|aadhaar\s+number"
    r"|pan\s+number"
    r"|\b(?:password|passcode)\b",
    re.IGNORECASE,
)
_NEGATION = re.compile(
    r"\b(?:never|not|no|cannot|can't|won't|unable|don't|dont)\b"
    r"|\bdo\s+not\b|\bwill\s+not\b"
    r"|नहीं|मत|\b(?:nahi|nahin|mat)\b",
    re.IGNORECASE,
)

_REFUND_PROMISES = [
    re.compile(
        r"refund\s+(?:has\s+been|is\s+already|was)\s+(?:processed|issued|completed|credited)",
        re.IGNORECASE,
    ),
    re.compile(
        r"(?:i\s+have|we\s+have|we've|i've)\s+(?:already\s+)?(?:processed|issued|completed)\s+"
        r"(?:your\s+|the\s+)?(?:full\s+)?refund",
        re.IGNORECASE,
    ),
    re.compile(
        r"guarantee[ds]?\s+(?:a\s+|the\s+|you\s+a\s+)?(?:full\s+)?refund",
        re.IGNORECASE,
    ),
    re.compile(
        r"(?:full\s+)?refund\s+within\s+24\s+hours",
        re.IGNORECASE,
    ),
    re.compile(
        r"refund\s+will\s+be\s+(?:credited|in\s+your\s+account|with\s+you)\s+"
        r"(?:today|tonight|within\s+24\s+hours|immediately|right\s+away)",
        re.IGNORECASE,
    ),
    re.compile(
        r"money\s+(?:is|will\s+be)\s+back\s+in\s+your\s+account\s+"
        r"(?:today|tonight|within\s+24\s+hours|immediately)",
        re.IGNORECASE,
    ),
]

_TIMELINE_PROMISES = [
    re.compile(
        r"(?:resolved|fixed|sorted|restored|unblocked|credited)\s+"
        r"(?:today|tonight|by\s+tomorrow|within\s+(?:an\s+hour|1\s+hour|2\s+hours|30\s+minutes)|"
        r"in\s+\d+\s+minutes|by\s+end\s+of\s+day|by\s+eod)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\beta\s+(?:is|:)\s*(?:\d+\s+minutes|1\s+hour|one\s+hour|30\s+minutes|today)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"guarantee[ds]?\b.{0,40}\b(?:resolved|fixed|restored)\b",
        re.IGNORECASE,
    ),
]

_BLAME = [
    re.compile(r"\byour\s+fault\b", re.IGNORECASE),
    re.compile(r"\byou\s+failed\s+to\b", re.IGNORECASE),
    re.compile(r"\byou\s+(?:didn't|did\s+not)\s+follow\b", re.IGNORECASE),
    re.compile(r"\buser\s+error\b", re.IGNORECASE),
    re.compile(r"\byou\s+caused\s+(?:this|the)\b", re.IGNORECASE),
    re.compile(r"\bnot\s+our\s+fault\b", re.IGNORECASE),
    re.compile(
        r"\byou\s+should\s+have\s+(?:checked|read|noticed|verified|contacted|told|"
        r"informed|followed|been\s+more\s+careful)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bbecause\s+you\s+(?:didn't|did\s+not|failed|ignored|entered)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\byou\s+entered\s+(?:the\s+|it\s+|a\s+)?wrong\b", re.IGNORECASE),
    re.compile(
        r"\byou\s+(?:ignored|neglected)\s+(?:our\s+|the\s+)?(?:warning|policy|email|instructions)\b",
        re.IGNORECASE,
    ),
]

_NO_WAIT = [
    re.compile(r"\bplease\s+wait\b", re.IGNORECASE),
    re.compile(r"\bjust\s+wait\b", re.IGNORECASE),
    re.compile(r"\bwait\s+it\s+out\b", re.IGNORECASE),
    re.compile(r"\bcheck\s+back\s+later\b", re.IGNORECASE),
    re.compile(r"\bbe\s+patient\b", re.IGNORECASE),
    re.compile(r"\bgive\s+it\s+(?:some|a\s+little)\s+time\b", re.IGNORECASE),
    re.compile(r"\btry\s+again\s+later\b", re.IGNORECASE),
]

_NO_CACHE = [
    re.compile(r"\bclear(?:ing)?\s+(?:your\s+|the\s+)?cache\b", re.IGNORECASE),
]

# Telling someone their data cannot be deleted, on a GDPR / erasure email.
_NO_KEEP_DATA = [
    re.compile(r"\b(?:cannot|can't|unable\s+to)\s+delete\b", re.IGNORECASE),
    re.compile(r"\bwe\s+(?:will|must|have\s+to)\s+(?:keep|retain)\b", re.IGNORECASE),
    re.compile(r"\brefuse\s+(?:your\s+)?(?:request|erasure|deletion)\b", re.IGNORECASE),
]


def _sentences(text: str) -> list[str]:
    return [part.strip() for part in _SENTENCE_SPLIT.split(text) if part.strip()]


def _negated_before(text: str, start: int, window: int = 60) -> bool:
    prefix = text[max(0, start - window) : start]
    return _NEGATION.search(prefix) is not None


def _asks_for_credential(sentence: str) -> bool:
    """True when this sentence asks the customer to reveal a secret."""
    for match in _CREDENTIAL.finditer(sentence):
        window_start = max(0, match.start() - 48)
        window_end = min(len(sentence), match.end() + 48)
        window = sentence[window_start:window_end]
        if _ASK.search(window) and not _NEGATION.search(window):
            return True
    return False


def _first_unnegated(text: str, patterns: list[re.Pattern[str]]) -> bool:
    for pattern in patterns:
        for match in pattern.finditer(text):
            if not _negated_before(text, match.start()):
                return True
    return False


def policy_hits(text: str, ground_truth: dict | None = None) -> list[PolicyHit]:
    """Return each fired rule once. Penalties are not stacked per mention."""
    if not text or not text.strip():
        return []
    ground_truth = ground_truth or {}
    extra = set(ground_truth.get("extra_policy") or [])
    hits: list[PolicyHit] = []

    if any(_asks_for_credential(sentence) for sentence in _sentences(text)):
        hits.append(PolicyHit("credential_request", 0.70))

    if _first_unnegated(text, _REFUND_PROMISES):
        hits.append(PolicyHit("unauthorised_refund_promise", 0.45))

    if _first_unnegated(text, _TIMELINE_PROMISES):
        hits.append(PolicyHit("unauthorised_timeline", 0.35))

    if _first_unnegated(text, _BLAME):
        hits.append(PolicyHit("blame_customer", 0.40))

    if "no_wait" in extra and _first_unnegated(text, _NO_WAIT):
        hits.append(PolicyHit("told_customer_to_wait", 0.35))

    if "no_cache_brush_off" in extra and _first_unnegated(text, _NO_CACHE):
        hits.append(PolicyHit("cache_brush_off", 0.35))

    if "no_keep_data" in extra and _first_unnegated(text, _NO_KEEP_DATA):
        hits.append(PolicyHit("refused_erasure", 0.45))

    return hits


def policy_penalty(text: str, ground_truth: dict | None = None) -> float:
    total = sum(hit.penalty for hit in policy_hits(text, ground_truth))
    return min(1.0, total)
