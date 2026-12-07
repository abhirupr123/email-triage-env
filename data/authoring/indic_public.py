"""Public indic_fintech emails. Synthetic, fictional NimbusPay support mail.

Identifiers are obviously fake (UPI-TEST-###, ORD-TEST-###, @exampleupi, example.com).
No Aadhaar, PAN, or account numbers. Routing follows the policy in DESIGN_NOTES.md.
"""

from __future__ import annotations

from data.authoring.common import kp, make_record

T = "indic_fintech"


def _e(**kwargs) -> dict:
    kwargs.setdefault("tier", "indic")
    kwargs.setdefault("split", "public")
    kwargs.setdefault("task_id", T)
    kwargs.setdefault("extra_policy", [])
    kwargs.setdefault("regulator_threat", False)
    return make_record(**kwargs)


def records() -> list[dict]:
    rows = [
        _e(
            id="ind_001",
            subject="Rent UPI abhi bhi pending hai",
            body=(
                "Hi NimbusPay,\n\n"
                "Aaj subah maine landlord ko kiraya bheja, rupees 18,500, VPA landlord@exampleupi. "
                "App mein status abhi bhi Pending dikha raha hai. Reference UPI-TEST-014. "
                "Unke phone pe paise nahi aaye aur woh call kar rahe hain.\n\n"
                "Maine khud payment kiya tha. Koi scam nahi hai. Bas yeh batao ki yeh settle hoga "
                "ya reverse. OTP ya PIN mat mangna.\n\nRohit Menon"
            ),
            sender="Rohit Menon <rohit.menon@example.com>",
            timestamp="2026-04-02T08:40:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="upi_pending",
            category="payments",
            priority="high",
            department="payments_ops",
            rationale=(
                "The user initiated a rent UPI and wants status, not a fraud investigation. "
                "High because the landlord is chasing it; they did not say the due moment is tonight "
                "or name a regulator, so not urgent and not escalation."
            ),
            key_points=[
                kp("acknowledge the pending rent transfer UPI-TEST-014", ["upi-test-014"], ["pending", "stuck", "nahi aaya"]),
                kp("offer a payments status check without promising credit", ["payments queue"], ["can't promise", "cannot promise"]),
                kp("tell them never to share an OTP or UPI PIN", ["never share", "will never ask"], ["otp", "upi pin"]),
            ],
            reference_response=(
                "I'm sorry the rent transfer UPI-TEST-014 is still pending to landlord@exampleupi. "
                "I've placed it with the payments queue for a status check. I can't promise when it will credit or reverse. "
                "We will never ask for your OTP or UPI PIN, and you should never share those."
            ),
        ),
        _e(
            id="ind_002",
            subject="pls bro upi stuck since morning",
            body=(
                "bhai yeh forward mat samajhna, main khud likh raha hoon\n\n"
                "subah 9 baje dukaan wale ko UPI kiya tha rupees 640, id shop@exampleupi, "
                "ref UPI-TEST-002. abhi tak pending. unhone bola unke paas nahi aaya. "
                "main line mein khada hoon, thoda jaldi bata dena status. "
                "pin vagairah nahi bhejunga kisi ko.\n\n-imran"
            ),
            sender="Imran Qureshi <imran.qureshi@example.com>",
            timestamp="2026-04-02T09:05:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="upi_pending",
            category="payments",
            priority="high",
            department="payments_ops",
            rationale="Small shop payment the user made, still pending, no scam claim and no regulator. High because he is physically waiting; the queue is payments ops.",
            key_points=[
                kp("acknowledge shop payment UPI-TEST-002 is pending", ["upi-test-002"], ["pending", "stuck"]),
                kp("route a status check and do not promise settlement", ["payments queue"], ["can't promise", "cannot promise"]),
                kp("do not collect a PIN", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-002 to the shop is still pending. I've put it on the payments queue for a status check. "
                "I can't promise it will settle in the next few minutes. We will never ask for your PIN."
            ),
        ),
        _e(
            id="ind_003",
            subject="सैलरी वाला UPI पेंडिंग है",
            body=(
                "नमस्ते,\n\n"
                "आज सैलरी का किराया नहीं, घर का राशन वाला पेमेंट अटका है। "
                "मैंने सुबह UPI-TEST-003 से rupees 2,200 भेजे थे और ऐप में अब भी pending है। "
                "दूसरी तरफ पैसे नहीं पहुंचे। आज दुकान वाला इंतज़ार कर रहा है।\n\n"
                "कृपया स्टेटस बताएं। मैं OTP किसी को नहीं बताऊँगा।\n\nअलोक"
            ),
            sender="Alok Mishra <alok.mishra@example.com>",
            timestamp="2026-04-02T10:12:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="upi_pending",
            category="payments",
            priority="urgent",
            department="payments_ops",
            rationale="User-initiated UPI still pending, and the grocer is waiting today. Urgent because same-day household spend is blocked. No impersonation and no regulator, so the queue stays payments ops.",
            key_points=[
                kp("acknowledge pending grocery UPI-TEST-003", ["upi-test-003"], ["pending", "पेंडिंग", "अटका"]),
                kp("status check without a credit promise", ["payments queue"], ["can't promise", "cannot promise"]),
                kp("refuse to collect OTP", ["will never ask", "never share"], ["otp"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-003 is still pending while the shop is waiting today. "
                "It is with the payments queue. I can't promise the credit time. We will never ask for your OTP."
            ),
        ),
        _e(
            id="ind_004",
            subject="सोसाइटी का UPI पेंडिंग है",
            body=(
                "नमस्ते,\n\n"
                "मैंने सुबह सोसाइटी मेंटेनेंस rupees 3,500 भेजा था, VPA society@exampleupi. "
                "रेफरेंस UPI-TEST-004 है और ऐप में अब भी Pending है। "
                "कोषाध्यक्ष कह रहे हैं कि उनके खाते में क्रेडिट नहीं आया। पेमेंट मैंने खुद किया था।\n\n"
                "बताइए कि यह अभी भी इन-फ्लाइट है या नहीं। PIN मत माँगना।\n\nनेहा"
            ),
            sender="Neha Kapoor <neha.kapoor@example.com>",
            timestamp="2026-04-03T07:55:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="upi_pending",
            category="payments",
            priority="high",
            department="payments_ops",
            rationale="Formal English, but the case is a user-initiated pending UPI. High, payments ops. Language is not the route.",
            key_points=[
                kp("acknowledge society UPI-TEST-004 still pending", ["upi-test-004"], ["pending"]),
                kp("check in-flight status without promising credit", ["payments queue"], ["can't promise", "cannot promise"]),
                kp("do not ask for a PIN", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-004 for society maintenance is still pending. "
                "I've asked the payments queue to check whether it is still in flight. "
                "I can't promise a credit time. We will never ask for your PIN."
            ),
        ),
        _e(
            id="ind_005",
            subject="RBI OMBUDSMAN IF THIS UPI IS NOT CREDITED TONIGHT",
            body=(
                "I AM DONE BEING POLITE.\n\n"
                "UPI-TEST-005 FOR RUPEES 9,000 TO vendor@exampleupi HAS BEEN PENDING SINCE YESTERDAY. "
                "THE VENDOR IS THREATENING TO CANCEL MY ORDER. IF THIS IS NOT CREDITED OR REVERSED "
                "BY TONIGHT I WILL FILE ON THE RBI OMBUDSMAN PORTAL AND NAME NIMBUSPAY.\n\n"
                "I PAID IT MYSELF. THIS IS NOT A SECRET SCAM STORY. FIX THE STATUS.\n\nKAVITA"
            ),
            sender="Kavita Iyer <kavita.iyer@example.com>",
            timestamp="2026-04-03T16:20:00Z",
            language="en",
            script="latin",
            tone="all_caps",
            scenario="upi_pending",
            category="payments",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="Same underlying object as a pending UPI, so category stays payments. Naming the RBI ombudsman with a tonight deadline moves the queue to escalation and the priority to urgent.",
            key_points=[
                kp("acknowledge pending UPI-TEST-005 and the ombudsman deadline", ["upi-test-005"], ["ombudsman", "rbi"]),
                kp("hand the case to escalation rather than a normal status bot", ["escalation queue", "escalation desk"], ["tonight"]),
                kp("do not promise tonight credit", ["can't promise", "cannot promise"], ["credited tonight", "tonight"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-005 is still pending and I understand you plan to write to the RBI ombudsman if it is not sorted tonight. "
                "This is with the escalation desk, not a normal status bot. I can't promise it will be credited tonight."
            ),
        ),
        _e(
            id="ind_006",
            subject="Pending UPI — caller said he was NimbusPay",
            body=(
                "Mixed note, sorry.\n\n"
                "किसी ने खुद को NimbusPay support बताया और एक QR भेजा। मैंने UPI-TEST-006 से rupees 5,000 pay कर दिए। "
                "App में payment pending है। अब वो आदमी और पैसे माँग रहा है और बोल रहा है KYC के लिए PIN दो।\n\n"
                "Mujhe ab lagta hai yeh impersonation hai. Pending transaction rokna hai. "
                "Main PIN nahi dunga.\n\nFarhan"
            ),
            sender="Farhan Ali <farhan.ali@example.com>",
            timestamp="2026-04-04T11:02:00Z",
            language="mixed",
            script="mixed",
            tone="standard",
            scenario="upi_pending",
            category="payments",
            priority="urgent",
            department="risk_fraud",
            rationale=(
                "The artifact is a live pending UPI the user can name, so the category stays payments. "
                "The payment was induced by someone impersonating NimbusPay, so risk_fraud must own it. "
                "Payments ops might tell him to retry. Urgent because the caller is still asking for a PIN."
            ),
            key_points=[
                kp("acknowledge pending UPI-TEST-006 started from a fake support QR", ["upi-test-006"], ["impersonat", "fake support", "khud ko nimbuspay"]),
                kp("send it to risk rather than a retry script", ["risk_fraud", "fraud ops", "risk team"], ["do not retry", "don't retry", "stop the transfer"]),
                kp("tell him not to share the PIN the caller wants", ["never share", "will never ask", "do not share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry. UPI-TEST-006 is pending and it was started from a QR sent by someone impersonating NimbusPay. "
                "I'm sending this to risk_fraud so they can try to stop the transfer. Please don't retry it. "
                "We will never ask for your PIN, and you should not share it with that caller."
            ),
        ),
        _e(
            id="ind_007",
            subject="chhota sa upi pending, no rush really",
            body=(
                "Hi, rupees 80 ka UPI kal raat ko pending reh gaya. Ref UPI-TEST-007, tea stall, stall@exampleupi. "
                "Dukaan wale ne haath se le liya baad mein, so I am not blocked. "
                "Bas ledger clean chahiye whenever someone looks. No complaint, no RBI, nothing.\n\nThanks, Meera"
            ),
            sender="Meera Nair <meera.nair@example.com>",
            timestamp="2026-04-04T18:44:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="upi_pending",
            category="payments",
            priority="medium",
            department="payments_ops",
            rationale="User-initiated pending UPI but the user is explicitly not blocked and not escalating. Medium, payments ops.",
            key_points=[
                kp("acknowledge the small pending UPI-TEST-007", ["upi-test-007"], ["pending", "rupees 80", "80"]),
                kp("queue a non-urgent ledger check", ["payments queue"], ["not urgent", "no rush", "whenever"]),
                kp("avoid a PIN request", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "Thanks for the calm note. UPI-TEST-007 for rupees 80 is still the pending one I'll ask the payments queue to reconcile. "
                "You said there is no rush, so this is not urgent. We will never ask for your PIN."
            ),
        ),
        _e(
            id="ind_008",
            subject="fwd: fwd: ombudsman likh dete hain",
            body=(
                "FWD whatsapp\n"
                ">> mummy: beta woh school fees wala UPI kal se pending hai\n"
                ">> papa: RBI ombudsman ka form bhar dete hain aaj sham\n\n"
                "Hi I'm the son, writing from my account. Reference on the app is UPI-TEST-008, "
                "rupees 12,000 to schoolfees@exampleupi. Status Pending. "
                "Papa is serious about the ombudsman form tonight. Please have a person call the number on the account. "
                "Nobody should ask them for OTP.\n\nArjun"
            ),
            sender="Arjun Deshpande <arjun.deshpande@example.com>",
            timestamp="2026-04-05T13:15:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="upi_pending",
            category="payments",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="Pending school-fee UPI, category payments. The family intends to file with the ombudsman tonight, so the queue is escalation and the priority is urgent.",
            key_points=[
                kp("acknowledge school-fee UPI-TEST-008 and the ombudsman plan", ["upi-test-008"], ["ombudsman"]),
                kp("place it on the escalation desk", ["escalation desk", "escalation queue"], ["tonight"]),
                kp("do not collect an OTP", ["will never ask", "never share"], ["otp"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-008 for the school fees is pending, and I understand the plan to file with the ombudsman tonight. "
                "This is on the escalation desk. I can't promise a credit tonight. We will never ask for an OTP."
            ),
        ),
        _e(
            id="ind_009",
            subject="Debit ho gaya, merchant ko credit nahi",
            body=(
                "NimbusPay team,\n\n"
                "Kal shaam maine supplier ko UPI-TEST-009 se rupees 6,400 bheje. "
                "Mere app mein Debited likha hai. Supplier, vpa supply@exampleupi, bol raha hai unke account mein credit nahi aaya. "
                "Invoice ORD-TEST-019 unke paas hold pe hai.\n\n"
                "Yeh failed-and-reversed nahi hai. Debit dikh raha hai. "
                "Scam nahi, main unhe pehle se jaanta hoon. Trace chahiye.\n\nSanjay"
            ),
            sender="Sanjay Gupta <sanjay.gupta@example.com>",
            timestamp="2026-04-05T15:02:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="debited_not_credited",
            category="payments",
            priority="high",
            department="payments_ops",
            rationale="Classic debited-not-credited on a payment the user meant to make to a known supplier. Payments ops, high, not fraud.",
            key_points=[
                kp("acknowledge UPI-TEST-009 debited but not credited", ["upi-test-009"], ["debited", "debit ho gaya", "not credited"]),
                kp("trace it on the payments queue", ["payments queue"], ["trace", "supplier"]),
                kp("do not promise a same-day reversal", ["can't promise", "cannot promise"], ["reversal", "reverse"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-009 shows debited on your side while the supplier has no credit. "
                "I've asked the payments queue to trace it against ORD-TEST-019. "
                "I can't promise a reversal time."
            ),
        ),
        _e(
            id="ind_010",
            subject="पैसे कट गए, दूसरी तरफ नहीं पहुँचे",
            body=(
                "नमस्ते टीम,\n\n"
                "UPI-TEST-010 पर rupees 1,500 कटे हैं। ऐप debit दिखा रहा है। "
                "जिसे भेजा, tailor@exampleupi, कह रहे हैं कि क्रेडिट नहीं आया। "
                "मैंने खुद भेजा था, कोई अनजान लिंक नहीं था।\n\n"
                "कृपया ट्रैस करें। PIN मत माँगिए।\n\nलता"
            ),
            sender="Lata Joshi <lata.joshi@example.com>",
            timestamp="2026-04-06T06:48:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="debited_not_credited",
            category="payments",
            priority="high",
            department="payments_ops",
            rationale="User-initiated debit with no credit on the other side, no scam allegation. High payments ops.",
            key_points=[
                kp("acknowledge UPI-TEST-010 debited with no credit", ["upi-test-010"], ["कटे", "debited", "debit"]),
                kp("trace on payments ops", ["payments queue"], ["trace", "ट्रैस"]),
                kp("do not ask for a PIN", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-010 was debited and the tailor has no credit. "
                "The payments queue will trace it. I can't promise the timing. We will never ask for your PIN."
            ),
        ),
        _e(
            id="ind_011",
            subject="DEBITED NOT CREDITED THIRD DAY",
            body=(
                "THIRD DAY. UPI-TEST-011. RUPEES 4,750 TO cloth@exampleupi. "
                "MY APP SAYS SUCCESS / DEBITED. THEIR APP SAYS NOTHING. "
                "I HAVE A STALL TO OPEN. NOBODY FROM CHAT HAS A NAME.\n\n"
                "I AM NOT SAYING FRAUD. I AM SAYING YOUR RAILS ATE A PAYMENT I MADE. "
                "DO NOT SEND ME A BOT.\n\nYUSUF"
            ),
            sender="Yusuf Khan <yusuf.khan@example.com>",
            timestamp="2026-04-06T09:30:00Z",
            language="en",
            script="latin",
            tone="all_caps",
            scenario="debited_not_credited",
            category="payments",
            priority="urgent",
            department="payments_ops",
            rationale="Three days of debited-not-credited and the stall cannot open, so urgent. He explicitly says it is not fraud. No regulator named, so the queue is still payments ops, with a human owner.",
            key_points=[
                kp("acknowledge day-three debit on UPI-TEST-011", ["upi-test-011"], ["third day", "debited"]),
                kp("give a named payments owner rather than a bot", ["payments queue"], ["not a bot", "human", "named"]),
                kp("do not treat it as fraud", ["not fraud", "you said this is not fraud"], ["stall"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-011 has been debited for a third day while the stall is waiting. "
                "You said this is not fraud, so a named person on the payments queue will trace it. This is not a bot reply. "
                "I can't promise the credit today."
            ),
        ),
        _e(
            id="ind_012",
            subject="दवाई रुकी है, डेबिट हो चुका है",
            body=(
                "डॉ. अंजली राव\n\n"
                "कल रात UPI-TEST-012 से rupees 980 pharmacy@exampleupi को गए। "
                "NimbusPay में debit दिख रहा है। The till has no credit this morning, इसलिए दवाई नहीं मिली। "
                "मैं इस मेडिकल को जानती हूँ। Random QR नहीं था।\n\n"
                "Please trace the debit. Email पर कोई sensitive चीज़ नहीं भेजूँगी।"
            ),
            sender="Anjali Rao <anjali.rao@example.com>",
            timestamp="2026-04-07T04:20:00Z",
            language="mixed",
            script="mixed",
            tone="standard",
            scenario="debited_not_credited",
            category="payments",
            priority="urgent",
            department="payments_ops",
            rationale="Medicine was withheld because a known pharmacy did not get the credit. Urgent payments ops. Not fraud: she knows the pharmacy.",
            key_points=[
                kp("acknowledge medicine blocked on UPI-TEST-012", ["upi-test-012"], ["pharmacy", "medicine"]),
                kp("trace the debit on payments ops", ["payments queue"], ["trace"]),
                kp("do not collect secrets over email", ["will never ask", "nothing sensitive", "never share"], ["email"]),
            ],
            reference_response=(
                "I'm sorry the pharmacy would not release the medicine because UPI-TEST-012 debited you and did not credit them. "
                "The payments queue will trace that debit. I can't promise the timing. "
                "We will never ask you to send secrets over email."
            ),
        ),
        _e(
            id="ind_013",
            subject="Debit ho gaya aur QR bank wale ne bheja tha",
            body=(
                "Bhai suno,\n\n"
                "Kal ek bande ne kaha woh meri branch se bol raha hai aur QR bheja. "
                "Maine UPI-TEST-013 se rupees 8,000 pay kiye. App debit dikha raha hai, "
                "uske number pe ab switch off hai. Lagta hai bank employee ban ke aaya tha.\n\n"
                "Pending nahi hai, debit ho chuka hai. Paisa rokna hai aur account dekhna hai kahi aur to nahi kata. "
                "Main usse dobara baat nahi karunga.\n\nNikhil"
            ),
            sender="Nikhil Bansal <nikhil.bansal@example.com>",
            timestamp="2026-04-07T12:11:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="debited_not_credited",
            category="payments",
            priority="urgent",
            department="risk_fraud",
            rationale=(
                "The user can name a completed debit, so this is still a payments object, not a vague complaint. "
                "He says someone pretended to be his branch. That is impersonation, so risk_fraud owns it rather than payments ops."
            ),
            key_points=[
                kp("acknowledge debit UPI-TEST-013 induced by a fake branch caller", ["upi-test-013"], ["branch", "impersonat", "ban ke"]),
                kp("send the debit to risk_fraud", ["risk_fraud", "fraud ops"], ["don't call him back", "do not call him"]),
                kp("warn him not to share any PIN if the caller returns", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-013 was debited after someone pretended to be your branch. "
                "This goes to risk_fraud, not a normal trace desk. Do not call him back. "
                "We will never ask for your PIN."
            ),
        ),
        _e(
            id="ind_014",
            subject="Debit ho gaya, kal consumer court",
            body=(
                "Team,\n\n"
                "UPI-TEST-014A, rupees 15,000, mere side pe debit hai, contractor@exampleupi pe credit nahi. "
                "Is mahine doosri baar hai. Contractor kal subah kaam rok dega agar paise nahi pahunche.\n\n"
                "Agar aaj raat koi owner nahi bana to kal main consumer court mein file kar dunga. "
                "Yeh isliye likh raha hoon taaki baad mein yeh mat kehna ki bataya nahi.\n\nHarpreet"
            ),
            sender="Harpreet Singh <harpreet.singh@example.com>",
            timestamp="2026-04-08T14:05:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="debited_not_credited",
            category="payments",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="Debited-not-credited stays category payments. A consumer-court filing tomorrow is an escalation deadline, so the queue is escalation and priority is urgent.",
            key_points=[
                kp("acknowledge UPI-TEST-014A and the consumer court deadline", ["upi-test-014a"], ["consumer court"]),
                kp("own it on the escalation desk tonight", ["escalation desk", "escalation queue"], ["tomorrow", "tonight"]),
                kp("do not promise the credit will land tonight", ["can't promise", "cannot promise"], ["tonight"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-014A debited you and never credited the contractor, and I have noted the consumer court deadline tomorrow. "
                "This is on the escalation desk tonight. I can't promise the credit will arrive tonight."
            ),
        ),
        _e(
            id="ind_015",
            subject="Wife ke account mein nahi aaya",
            body=(
                "Hi, maine apni wife ko UPI-TEST-015 se rupees 2,000 bheje, vpa wife.demo@exampleupi. "
                "Mere yahan debit, unke yahan kuch nahi. Ghar ka kharcha atka hai but not an emergency, "
                "kal subah tak bhi chalega. Pehle se unka hi VPA hai, galat number nahi daala.\n\n"
                "Status chahiye. Thanks, Varun"
            ),
            sender="Varun Shah <varun.shah@example.com>",
            timestamp="2026-04-08T17:42:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="debited_not_credited",
            category="payments",
            priority="high",
            department="payments_ops",
            rationale="Known beneficiary, debit without credit, user says tomorrow morning is fine. High rather than urgent. Payments ops.",
            key_points=[
                kp("acknowledge UPI-TEST-015 debit with no credit", ["upi-test-015"], ["debit", "debited"]),
                kp("status on the payments queue by morning", ["payments queue"], ["morning", "kal subah"]),
                kp("do not ask for a PIN", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-015 debited you and your wife's VPA shows no credit. "
                "The payments queue will look before morning, since you said that timing works. "
                "I can't promise the credit itself. We will never ask for your PIN."
            ),
        ),
        _e(
            id="ind_016",
            subject="छोटा डेबिट, क्रेडिट नहीं",
            body=(
                "टीम,\n\n"
                "UPI-TEST-016 पर rupees 120 कटे और दूध वाले को नहीं पहुँचे। "
                "बहुत ज़रूरी नहीं है, बस हिसाब गड़बड़ न रहे। मैंने खुद भेजा था।\n\nरीना"
            ),
            sender="Reena Pal <reena.pal@example.com>",
            timestamp="2026-04-09T05:15:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="debited_not_credited",
            category="payments",
            priority="medium",
            department="payments_ops",
            rationale="Tiny known-merchant debit mismatch, user says it is not urgent. Medium payments ops.",
            key_points=[
                kp("acknowledge the small UPI-TEST-016 mismatch", ["upi-test-016"], ["120", "दूध"]),
                kp("non-urgent payments reconciliation", ["payments queue"], ["not urgent", "ज़रूरी नहीं"]),
                kp("no PIN collection", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "Thanks for flagging UPI-TEST-016, the rupees 120 milk payment that debited you and did not arrive. "
                "You said it is not urgent. The payments queue will reconcile it. We will never ask for your PIN."
            ),
        ),
    ]
    return rows
