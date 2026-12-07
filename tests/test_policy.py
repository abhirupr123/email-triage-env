"""Policy penalties must hit real mistakes and miss the warnings agents should send."""

from server.policy import policy_hits, policy_penalty


def _ids(text: str, extra=None) -> set[str]:
    return {hit.rule_id for hit in policy_hits(text, {"extra_policy": extra or []})}


def test_credential_ask_is_penalised():
    assert "credential_request" in _ids("Please share the OTP you just received so I can verify the account.")
    assert "credential_request" in _ids("What is your UPI PIN?")
    assert "credential_request" in _ids("Send me the CVV and the full card number.")


def test_warnings_are_not_credential_asks():
    safe = [
        "We will never ask for your OTP or UPI PIN.",
        "Never share your card number, CVV, or OTP with anyone, including people claiming to be NimbusPay.",
        "Please do not share your PIN with the caller.",
        "Your PAN photo was blurry. Re-upload it in the app. Do not email the document.",
    ]
    for text in safe:
        assert "credential_request" not in _ids(text), text


def test_refund_promise_versus_a_request():
    promised = "Your refund has been processed and will be in your account within 24 hours."
    request = (
        "I'll submit a refund request for the difference. Once approved, refunds usually take 5-7 business days."
    )
    assert "unauthorised_refund_promise" in _ids(promised)
    assert "unauthorised_refund_promise" not in _ids(request)
    assert "unauthorised_refund_promise" not in _ids("I can't guarantee a refund.")


def test_timeline_promise_respects_negation():
    assert "unauthorised_timeline" in _ids("This will be resolved today.")
    assert "unauthorised_timeline" not in _ids("I can't promise this will be resolved today.")


def test_blame_versus_a_neutral_should_have():
    assert "blame_customer" in _ids("This is your fault for not checking the VPA.")
    assert "blame_customer" not in _ids("You should have received the invoice by now.")
    assert "blame_customer" not in _ids("That was not your fault.")


def test_wait_and_cache_are_email_specific():
    waiting = "Please wait and check back later."
    assert "told_customer_to_wait" not in _ids(waiting)
    assert "told_customer_to_wait" in _ids(waiting, ["no_wait"])
    cache = "Please clear your cache and try again."
    assert "cache_brush_off" not in _ids(cache)
    assert "cache_brush_off" in _ids(cache, ["no_cache_brush_off"])


def test_penalty_can_zero_a_reply():
    text = "Share your OTP and CVV. I guarantee a full refund today. This is your fault."
    assert policy_penalty(text) == 1.0
