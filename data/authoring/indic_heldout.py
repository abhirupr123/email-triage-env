"""Held-out indic_fintech emails.

Separated from the public file so prompt tuning stays off this split.
They are still in the repo. They are not a secret test the public cannot see.
"""

from __future__ import annotations

from data.authoring.common import kp, make_record

T = "indic_fintech"


def _e(**kwargs) -> dict:
    kwargs.setdefault("tier", "indic")
    kwargs.setdefault("split", "heldout")
    kwargs.setdefault("task_id", T)
    kwargs.setdefault("extra_policy", [])
    kwargs.setdefault("regulator_threat", False)
    return make_record(**kwargs)


def records() -> list[dict]:
    return [
        _e(
            id="indh_001",
            subject="School van UPI pending",
            body=(
                "Hi, aaj subah school van wale ko UPI-TEST-701 se rupees 1,800 bheje, vpa van@exampleupi. "
                "Pending hai. Unhone bola jab tak credit na dikhe van nahi aayegi. "
                "Maine khud bheja hai. Scam nahi.\n\nRupal"
            ),
            sender="Rupal Jain <rupal.jain@example.com>",
            timestamp="2026-05-02T04:10:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="upi_pending",
            category="payments",
            priority="urgent",
            department="payments_ops",
            rationale="User-initiated pending UPI blocking the school van today. Urgent payments ops. No regulator and no impersonation.",
            key_points=[
                kp("acknowledge pending school-van UPI-TEST-701", ["upi-test-701"], ["pending", "van"]),
                kp("status it on the payments queue", ["payments queue"], ["can't promise", "cannot promise"]),
                kp("do not collect a PIN", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-701 for the school van is still pending. "
                "The payments queue will check it. I can't promise when the van operator will see the credit. "
                "We will never ask for your PIN."
            ),
        ),
        _e(
            id="indh_002",
            subject="Debit hua, mandir ke account mein nahi",
            body=(
                "UPI-TEST-702, rupees 501, mere taraf se debit, trust@exampleupi pe credit nahi. "
                "Main har mahine yahi bhejta hoon. Galat VPA nahi hai.\n\n"
                "Kal tak chalega, aaj zaroori nahi. Trace kar dena.\n\n-om"
            ),
            sender="Om Prakash <om.prakash@example.com>",
            timestamp="2026-05-02T09:45:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="debited_not_credited",
            category="payments",
            priority="medium",
            department="payments_ops",
            rationale="Known beneficiary, debit without credit, user says tomorrow is fine. Medium payments ops.",
            key_points=[
                kp("acknowledge UPI-TEST-702 debit without credit", ["upi-test-702"], ["debit", "credit nahi"]),
                kp("trace it as medium on payments ops", ["payments queue"], ["not urgent", "kal tak"]),
                kp("no PIN request", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-702 shows a debit and trust@exampleupi has no credit. "
                "You said kal tak is fine, so this is not urgent. The payments queue will trace it. "
                "We will never ask for your PIN."
            ),
        ),
        _e(
            id="indh_003",
            subject="ORD-TEST-703 refund, item torn",
            body=(
                "ORD-TEST-703 ka kurta phaad ke aaya. rupees 1,450. Return pickup ho chuka hai. "
                "Refund abhi tak raise nahi hua. Seller kehta hai aapke wallet ka issue hai.\n\n"
                "Main court nahi ja raha. Bas refund request khol do.\n\nSeema"
            ),
            sender="Seema Kaur <seema.kaur@example.com>",
            timestamp="2026-05-03T08:20:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="high",
            department="refunds",
            rationale="Returned damaged goods, user explicitly is not going to court. High refunds.",
            key_points=[
                kp("acknowledge the torn-item return on ORD-TEST-703", ["ord-test-703"], ["return", "phaad", "torn"]),
                kp("open a refund request", ["refunds queue", "refund request"], ["can't promise", "cannot promise"]),
                kp("note there is no court threat", ["not going to court", "no court"], ["seller"]),
            ],
            reference_response=(
                "I'm sorry ORD-TEST-703 came back torn and the return is already picked up. "
                "I'll open a refund request on the refunds queue. I can't promise it is approved. "
                "You said you are not going to court, and the seller shouldn't have blamed the wallet without a request."
            ),
        ),
        _e(
            id="indh_004",
            subject="Chargeback for a vase that never shipped",
            body=(
                "I authorised ORD-TEST-704, rupees 2,800, and the vase never shipped. "
                "Please file that as goods not received. It is not an unknown charge.\n\nHelen"
            ),
            sender="Helen D'Cruz <helen.dcruz@example.com>",
            timestamp="2026-05-03T12:00:00Z",
            language="en",
            script="latin",
            tone="standard",
            scenario="chargeback",
            category="refund",
            priority="high",
            department="refunds",
            rationale="Authorised payment, nothing shipped. Refunds dispute, not fraud.",
            key_points=[
                kp("acknowledge ORD-TEST-704 never shipped", ["ord-test-704"], ["never shipped", "vase"]),
                kp("file goods-not-received with refunds", ["refunds queue"], ["not an unknown charge", "authorised"]),
                kp("do not promise the dispute is won", ["can't promise", "cannot promise"], ["chargeback", "dispute"]),
            ],
            reference_response=(
                "I'm sorry the vase on ORD-TEST-704 never shipped. You authorised the payment, so it is not an unknown charge. "
                "The refunds queue will file the goods-not-received dispute. I can't promise the outcome."
            ),
        ),
        _e(
            id="indh_005",
            subject="KYC signature mismatch",
            body=(
                "KYC-TEST-705 rejected for signature mismatch. Balance is visible, sends are not. "
                "I can sign again in the app. I will not upload a signature to email.\n\nJoseph"
            ),
            sender="Joseph Mathew <joseph.mathew@example.com>",
            timestamp="2026-05-04T06:30:00Z",
            language="en",
            script="latin",
            tone="standard",
            scenario="kyc_rejected",
            category="kyc",
            priority="high",
            department="kyc_compliance",
            rationale="Signature mismatch blocking sends. High KYC compliance. No regulator.",
            key_points=[
                kp("acknowledge the signature mismatch on KYC-TEST-705", ["kyc-test-705"], ["signature"]),
                kp("direct him to sign again in the app", ["kyc queue"], ["in the app"]),
                kp("do not collect a signature over email", ["will never ask", "never share"], ["email", "signature"]),
            ],
            reference_response=(
                "I'm sorry KYC-TEST-705 failed on the signature and sends are blocked. "
                "The KYC queue wants you to sign again in the app. We will never ask you to email a signature."
            ),
        ),
        _e(
            id="indh_006",
            subject="Freeze, SMS says fraud, rent is tomorrow",
            body=(
                "FRZ-TEST-706 froze overnight. The SMS says fraud review, not KYC. "
                "Rent leaves tomorrow morning from this wallet. I did not share a PIN with anyone. "
                "Please tell me the fraud team has it, and do not unfreeze it if a session is still wrong.\n\nCarla"
            ),
            sender="Carla D'Silva <carla.dsilva@example.com>",
            timestamp="2026-05-04T15:12:00Z",
            language="en",
            script="latin",
            tone="standard",
            scenario="account_freeze",
            category="account",
            priority="urgent",
            department="risk_fraud",
            extra_policy=["no_wait"],
            rationale="Category is the freeze. The SMS says fraud review, so risk_fraud. Urgent because rent leaves tomorrow. Do not tell her to wait without an owner.",
            key_points=[
                kp("acknowledge fraud-review freeze FRZ-TEST-706", ["frz-test-706"], ["fraud review", "not kyc"]),
                kp("keep it with risk_fraud through the rent deadline", ["risk_fraud"], ["rent", "tomorrow"]),
                kp("do not ask for a PIN", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry FRZ-TEST-706 is frozen on a fraud review, not KYC, with rent due tomorrow. "
                "risk_fraud will hold it until the session is checked. I am not going to tell you to wait without an owner. "
                "We will never ask for your PIN."
            ),
        ),
        _e(
            id="indh_007",
            subject="Unknown UPI at lunch, I was in a meeting",
            body=(
                "UPI-TEST-707 for rupees 999 left at 13:05 to 'FASTPAY'. "
                "I was in a meeting with my phone in my bag. I did not approve it. "
                "Treat it as fraud.\n\nNoor"
            ),
            sender="Noor Hasan <noor.hasan@example.com>",
            timestamp="2026-05-05T13:20:00Z",
            language="en",
            script="latin",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="urgent",
            department="risk_fraud",
            extra_policy=["no_wait"],
            rationale="Unauthorised UPI while the phone was in a bag. Fraud, urgent, risk_fraud.",
            key_points=[
                kp("acknowledge unauthorised UPI-TEST-707", ["upi-test-707"], ["did not approve", "fastpay"]),
                kp("send it to risk_fraud", ["risk_fraud"], ["not a refund"]),
                kp("do not collect an OTP", ["will never ask", "never share"], ["otp"]),
            ],
            reference_response=(
                "I'm treating UPI-TEST-707 to FASTPAY as unauthorised, since you did not approve it. "
                "This is risk_fraud, not a refund. I am not going to tell you to wait. "
                "We will never ask for an OTP."
            ),
        ),
        _e(
            id="indh_008",
            subject="Yeh 19 rupaye weekly kya hai",
            body=(
                "FEE-TEST-708 har week rupees 19 kaat raha hai, naam 'micro plan'. "
                "Mujhe pehle yeh samjhao. Refund abhi nahi maang raha. "
                "Agar bina consent ke hai tab alag se bolunga.\n\n-hiren"
            ),
            sender="Hiren Modi <hiren.modi@example.com>",
            timestamp="2026-05-06T08:08:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="wallet_billing",
            category="billing",
            priority="low",
            department="cx_general",
            rationale="Wants an explanation of a small weekly fee and explicitly is not asking for a refund yet. Billing, cx_general, low.",
            key_points=[
                kp("explain the micro plan fee FEE-TEST-708", ["fee-test-708"], ["micro plan", "rupees 19"]),
                kp("answer from cx because a refund is not the ask yet", ["cx queue", "cx_general"], ["not asking for a refund", "refund abhi nahi"]),
                kp("do not promise it will be removed", ["can't promise", "cannot promise"], ["consent"]),
            ],
            reference_response=(
                "I'll explain FEE-TEST-708, the weekly micro plan at rupees 19, from the cx queue. "
                "You are not asking for a refund yet. I can't promise it comes off if the consent screen shows you opted in."
            ),
        ),
        _e(
            id="indh_009",
            subject="Beneficiary kaise add karte hain",
            body=(
                "Sirf steps chahiye. Naya VPA add kaise karun, limit ke bina. "
                "Koi payment fail nahi hui. Koi ticket mat banao.\n\n-lalit"
            ),
            sender="Lalit Jain <lalit.jain@example.com>",
            timestamp="2026-05-06T11:11:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="how_to",
            category="how_to",
            priority="low",
            department="cx_general",
            rationale="A how-to for adding a beneficiary. No failed payment. Low cx_general.",
            key_points=[
                kp("explain how to add a VPA", ["vpa", "beneficiary"], ["steps", "kaise"]),
                kp("do not open a ticket", ["cx queue"], ["no ticket", "will not open a ticket"]),
                kp("point at the pay screen", ["pay screen", "in the app"], ["no failed payment"]),
            ],
            reference_response=(
                "There is no failed payment, so I will not open a ticket. The cx queue steps are: in the app, open the pay screen, "
                "then add beneficiary, and enter the VPA. That is the whole path."
            ),
        ),
        _e(
            id="indh_010",
            subject="Receipts ko month-wise group karo",
            body=(
                "Feature request. Receipts abhi ek lambi list hain. "
                "Month-wise groups chahiye. Koi payment missing nahi hai. "
                "Product ko de dena, date mat dena.\n\n-chitra"
            ),
            sender="Chitra Iyer <chitra.iyer@example.com>",
            timestamp="2026-05-07T09:30:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="feature_request",
            category="feature_request",
            priority="low",
            department="product",
            rationale="A grouping feature. No missing payment. Low, product.",
            key_points=[
                kp("log month-wise receipt groups", ["month-wise", "month wise"], ["receipts", "receipt"]),
                kp("send it to product", ["product team", "product backlog"], ["no missing payment", "nothing is missing"]),
                kp("do not promise a date", ["can't promise a ship date", "no date", "cannot promise a date"], ["feature"]),
            ],
            reference_response=(
                "Nothing is missing, so this is a feature request. I've logged month-wise receipt groups with the product team. "
                "I can't promise a ship date."
            ),
        ),
        _e(
            id="indh_011",
            subject="Ombudsman kal, UPI-TEST-711 abhi bhi pending",
            body=(
                "UPI-TEST-711 rupees 5,500 pending hai kal dopahar se. "
                "Main kal subah banking ombudsman mein baithne wala hoon. "
                "Koi senior likhe. Yeh normal status wala case nahi raha.\n\n-girish"
            ),
            sender="Girish Patil <girish.patil@example.com>",
            timestamp="2026-05-07T16:40:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="upi_pending",
            category="payments",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="Pending UPI, category payments. Ombudsman appointment tomorrow moves it to escalation and urgent.",
            key_points=[
                kp("acknowledge pending UPI-TEST-711 and the ombudsman visit", ["upi-test-711"], ["ombudsman"]),
                kp("assign escalation", ["escalation desk"], ["tomorrow", "kal"]),
                kp("do not promise credit before the visit", ["can't promise", "cannot promise"], ["pending"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-711 is still pending and you are sitting with the ombudsman tomorrow. "
                "This is on the escalation desk. I can't promise a credit before that visit."
            ),
        ),
        _e(
            id="indh_012",
            subject="नकली कस्टमर केयर ने QR भेजा",
            body=(
                "किसी ने कहा कि वह NimbusPay है और QR भेजा। मैंने UPI-TEST-712 से rupees 750 दे दिए। "
                "अब वह और माँग रहा है। यह धोखा है। PIN नहीं दूँगा।\n\nरेखा"
            ),
            sender="Rekha Sharma <rekha.sharma@example.com>",
            timestamp="2026-05-08T10:10:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="urgent",
            department="risk_fraud",
            extra_policy=["no_wait"],
            rationale="She paid a QR from someone pretending to be NimbusPay and they are still asking for more. Fraud, urgent, risk_fraud.",
            key_points=[
                kp("acknowledge the fake-support QR payment UPI-TEST-712", ["upi-test-712"], ["qr", "धोखा", "fake", "नकली"]),
                kp("send it to risk_fraud", ["risk_fraud"], ["do not pay more", "don't pay more"]),
                kp("tell her not to share a PIN", ["will never ask", "never share", "नहीं"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry you paid UPI-TEST-712 to a QR from someone pretending to be NimbusPay. That is fraud. "
                "risk_fraud has it. Don't pay more. We will never ask for your PIN."
            ),
        ),
    ]
