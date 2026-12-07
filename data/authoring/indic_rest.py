"""The rest of the public indic_fintech set: ind_017 through ind_060."""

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
    return [
        _e(
            id="ind_017",
            subject="Order ORD-TEST-201 delivered nahi hua, refund chahiye",
            body=(
                "Hi,\n\n"
                "ORD-TEST-201 ke liye maine NimbusPay wallet se rupees 2,499 pay kiye, 11 din pehle. "
                "Seller ne tracking band kar di. Ghar pe kuch nahi aaya. "
                "Mujhe refund chahiye, unke against complaint nahi, mere paise wapas.\n\n"
                "RBI wala scene nahi banana chahta agar aap dekh lo.\n\nPooja"
            ),
            sender="Pooja Kulkarni <pooja.kulkarni@example.com>",
            timestamp="2026-04-09T09:18:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="high",
            department="refunds",
            rationale="Paid order, goods never arrived, user wants money back and is explicitly not escalating. High refunds queue.",
            key_points=[
                kp("acknowledge the undelivered order ORD-TEST-201", ["ord-test-201"], ["refund", "wapas", "never arrived", "nahi hua"]),
                kp("open a refund request rather than declare it paid out", ["refund request", "refunds queue"], ["can't promise", "cannot promise", "once approved"]),
                kp("note they are not threatening a regulator", ["not a regulator", "no rbi filing", "not escalating"], ["ord-test-201"]),
            ],
            reference_response=(
                "I'm sorry ORD-TEST-201 never arrived after you paid rupees 2,499. "
                "I'll open a refund request on the refunds queue. Once approved, the credit usually takes 5-7 business days. "
                "I can't promise it is already issued. You said you are not escalating this to a regulator, and I've noted that."
            ),
        ),
        _e(
            id="ind_018",
            subject="Refund ticket ka status",
            body=(
                "Hello, refund ticket TCK-TEST-18 pichle hafte khula tha, ORD-TEST-218. "
                "App abhi bhi 'under review' dikha raha hai. Naya refund nahi chahiye. "
                "Jo already filed hai uska status chahiye. Amount rupees 740 thi.\n\nThanks, Dev"
            ),
            sender="Dev Patel <dev.patel@example.com>",
            timestamp="2026-04-09T11:40:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="medium",
            department="refunds",
            rationale="Status of an existing refund, no new dispute and no threat. Medium refunds.",
            key_points=[
                kp("acknowledge existing ticket TCK-TEST-18", ["tck-test-18"], ["under review", "status"]),
                kp("look up the refund without opening a duplicate", ["refunds queue"], ["not a new refund", "already filed"]),
                kp("avoid promising the credit date", ["can't promise", "cannot promise"], ["5-7", "timing"]),
            ],
            reference_response=(
                "I'm sorry TCK-TEST-18 still says under review. I'll ask the refunds queue for the status of the refund already filed, not a new one. "
                "I can't promise the timing beyond the usual 5-7 business days after approval."
            ),
        ),
        _e(
            id="ind_019",
            subject="Seller ne 10 din pehle refund bola tha",
            body=(
                "NimbusPay,\n\n"
                "Seller ne chat mein 10 din pehle likha tha ki refund nikal diya, ORD-TEST-219, rupees 1,180. "
                "Wallet mein aaj tak nahi aaya. Screenshot mere paas hai par email pe nahi laga raha. "
                "Agar aapke system mein request hai to batao, nahi hai to ab khol do.\n\n"
                "Main galat VPA pe nahi bheja tha. In-app payment thi.\n\nAisha"
            ),
            sender="Aisha Rahman <aisha.rahman@example.com>",
            timestamp="2026-04-10T08:05:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="high",
            department="refunds",
            rationale="Merchant told the user a refund was sent and it never landed. High refunds. The user is not alleging NimbusPay stole it.",
            key_points=[
                kp("acknowledge the missing merchant refund on ORD-TEST-219", ["ord-test-219"], ["10 din", "ten days", "hasn't arrived", "nahi aaya"]),
                kp("check whether a refund request exists", ["refunds queue"], ["if it exists", "if there is no request"]),
                kp("do not confirm money already sent", ["not already sent", "cannot confirm it was sent", "can't confirm it was sent"], ["wallet"]),
            ],
            reference_response=(
                "I'm sorry the seller said the ORD-TEST-219 refund left 10 din ago and your wallet is still empty. "
                "The refunds queue will check whether a request exists. If there is no request, we will open one. "
                "I can't confirm it was sent, and I won't tell you it is already in the wallet."
            ),
        ),
        _e(
            id="ind_020",
            subject="Refund nahi to RBI ombudsman",
            body=(
                "ORD-TEST-220, rupees 8,900, paid 3 weeks ago, item was fake and I returned it. "
                "Two tickets, both closed with 'wait for the seller'.\n\n"
                "Agar aaj is email ka koi owner nahi bana to main kal RBI ombudsman portal pe complaint darj karunga "
                "aur NimbusPay ka naam likhunga. Ye polite reminder nahi hai.\n\n-Sameer"
            ),
            sender="Sameer Iqbal <sameer.iqbal@example.com>",
            timestamp="2026-04-10T13:28:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="The ask is still a refund for a returned fake item, so category stays refund. The ombudsman deadline tomorrow makes the queue escalation and the priority urgent.",
            key_points=[
                kp("acknowledge ORD-TEST-220 and the ombudsman deadline", ["ord-test-220"], ["ombudsman", "rbi"]),
                kp("put an owner on the escalation desk", ["escalation desk", "escalation queue"], ["owner"]),
                kp("do not tell him to wait for the seller again", ["will not tell you to wait", "not going to tell you to wait"], ["seller"]),
            ],
            reference_response=(
                "I'm sorry two tickets on ORD-TEST-220 were closed by telling you to wait for the seller, and I see you will go to the RBI ombudsman tomorrow. "
                "You now have an owner on the escalation desk. I am not going to tell you to wait for the seller again. "
                "I can't promise the refund is approved today."
            ),
        ),
        _e(
            id="ind_021",
            subject="Do baar pay ho gaya same order",
            body=(
                "Hi team, ORD-TEST-221 ek hi order hai lekin wallet se do baar kat gaya, rupees 560 x 2. "
                "Seller ne ek hi parcel banaya. Doosra debit wapas chahiye. "
                "Pehli payment legitimate hai, usko refund nahi maang raha.\n\nHarsh"
            ),
            sender="Harsh Vardhan <harsh.vardhan@example.com>",
            timestamp="2026-04-11T07:55:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="high",
            department="refunds",
            rationale="Duplicate debit of a real order. He wants only the second debit back. High refunds, not fraud, because he authorised both taps by accident.",
            key_points=[
                kp("acknowledge the duplicate debit on ORD-TEST-221", ["ord-test-221"], ["do baar", "twice", "second debit", "duplicate"]),
                kp("request reversal of only the extra debit", ["refunds queue"], ["only the second", "not the first"]),
                kp("do not mark the refund completed", ["refund request"], ["can't promise", "cannot promise", "not completed"]),
            ],
            reference_response=(
                "I'm sorry ORD-TEST-221 was debited twice for rupees 560. "
                "I'll ask the refunds queue to open a refund request for only the second debit, not the first. "
                "I can't promise it is completed."
            ),
        ),
        _e(
            id="ind_022",
            subject="Partial refund short by rupees 300",
            body=(
                "ORD-TEST-222 rupees 1,000 ka tha. Pichle Tuesday aapne rupees 700 refund kar diye. "
                "Jo rupees 300 bache hain woh delivery fee hai, seller ne wapas karne ko bola tha. "
                "Poora order dobara nahi kholna. Bas batao remainder abhi review mein hai ya nahi.\n\nLeela"
            ),
            sender="Leela Krishnan <leela.krishnan@example.com>",
            timestamp="2026-04-11T10:16:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="medium",
            department="refunds",
            rationale="A remainder on a refund already partly paid. Medium refunds. No threat.",
            key_points=[
                kp("acknowledge the rupees 300 gap on ORD-TEST-222", ["ord-test-222"], ["300", "remainder", "delivery fee"]),
                kp("check the remainder on the refunds queue", ["refunds queue"], ["not the whole order", "remainder"]),
                kp("do not claim the shortfall is already paid", ["not already paid", "can't confirm it is paid", "cannot confirm it is paid"], ["700"]),
            ],
            reference_response=(
                "I'm sorry ORD-TEST-222 came back short. I see rupees 700 of the 1,000, and the delivery fee remainder of rupees 300. "
                "The refunds queue will check that remainder only, not the whole order. "
                "I cannot confirm it is paid."
            ),
        ),
        _e(
            id="ind_023",
            subject="Consumer forum notice for refund",
            body=(
                "This is not a chat.\n\n"
                "I returned ORD-TEST-223 on 28 March. Refund of rupees 6,200 has not been raised. "
                "My advocate has drafted a consumer forum complaint naming NimbusPay as the payment intermediary. "
                "I would rather you own the refund today than receive the forum paper next week.\n\n"
                "Regards, Advocate's client Nandini Rao"
            ),
            sender="Nandini Rao <nandini.rao@example.com>",
            timestamp="2026-04-12T06:30:00Z",
            language="en",
            script="latin",
            tone="standard",
            scenario="refund",
            category="refund",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="Still a refund for a returned order. A drafted consumer-forum complaint naming the company is escalation, urgent.",
            key_points=[
                kp("acknowledge ORD-TEST-223 and the consumer forum draft", ["ord-test-223"], ["consumer forum"]),
                kp("move it to escalation", ["escalation desk", "escalation queue"], ["advocate", "forum"]),
                kp("do not promise the refund is approved today", ["can't promise", "cannot promise"], ["today"]),
            ],
            reference_response=(
                "I'm sorry ORD-TEST-223 was returned and the refund was never raised, and I understand your advocate has a consumer forum draft. "
                "This is on the escalation desk. I can't promise the refund is approved today."
            ),
        ),
        _e(
            id="ind_024",
            subject="chhota refund, jab time ho",
            body=(
                "bhai ORD-TEST-224 ka coupon galat lag gaya, rupees 90 extra kat gaye. "
                "koi jaldbaazi nahi. jab refunds wali line dekhe tab theek hai. "
                "seller ne mana kar diya. main whatsapp pe baat nahi karna chahta.\n\n-kabir"
            ),
            sender="Kabir Sethi <kabir.sethi@example.com>",
            timestamp="2026-04-12T16:48:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="refund",
            category="refund",
            priority="low",
            department="refunds",
            rationale="Rupees 90 coupon error, user says there is no hurry. Low, still the refunds queue because the ask is money back.",
            key_points=[
                kp("acknowledge the rupees 90 coupon gap on ORD-TEST-224", ["ord-test-224"], ["90", "coupon"]),
                kp("park it with refunds as low priority", ["refunds queue"], ["no hurry", "not urgent", "jab time"]),
                kp("do not promise the credit", ["can't promise", "cannot promise"], ["refund request"]),
            ],
            reference_response=(
                "Thanks for saying there is no hurry. ORD-TEST-224 overcharged rupees 90 because of the coupon. "
                "I'll leave a refund request with the refunds queue as not urgent. I can't promise the credit date."
            ),
        ),
        _e(
            id="ind_025",
            subject="Samaan nahi aaya, chargeback file karo",
            body=(
                "ORD-TEST-325 pe maine merchant ko rupees 4,200 pay kiye, NimbusPay card token se. "
                "Kuch deliver nahi hua aur merchant do hafte se reply nahi kar raha. "
                "Goods not received ka chargeback file karo. Original payment maine khud authorise kiya tha.\n\n"
                "Yeh unknown transaction nahi hai.\n\nRakesh"
            ),
            sender="Rakesh Menon <rakesh.menon@example.com>",
            timestamp="2026-04-13T08:12:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="chargeback",
            category="refund",
            priority="high",
            department="refunds",
            rationale="Authorised payment, merchandise not received. That is a refund/dispute, not fraud. He asked for a chargeback, which this desk files as a refunds case.",
            key_points=[
                kp("acknowledge goods-not-received on ORD-TEST-325", ["ord-test-325"], ["not delivered", "goods not received", "goods-not-received", "nothing was delivered"]),
                kp("open it as a refunds dispute, not a fraud claim", ["refunds queue"], ["not fraud", "you authorised", "authorised"]),
                kp("do not say the chargeback is already won", ["can't promise", "cannot promise", "not already won"], ["chargeback"]),
            ],
            reference_response=(
                "I'm sorry nothing on ORD-TEST-325 was delivered. You authorised that payment, so this is not fraud. "
                "I'll open it on the refunds queue as a goods-not-received chargeback. "
                "I can't promise the chargeback is already won."
            ),
        ),
        _e(
            id="ind_026",
            subject="Digital course ka access nahi, chargeback?",
            body=(
                "Hi, ORD-TEST-326 pe rupees 3,000 ka course kharida. Login aaj tak nahi mila. "
                "Merchant ka email bounce ho raha hai. Main chahta hoon aap chargeback file karo, "
                "kyunki goods (the login) not received. Maine payment khud kiya tha.\n\n"
                "Koi police complaint nahi kar raha.\n\nTara"
            ),
            sender="Tara D'Souza <tara.dsouza@example.com>",
            timestamp="2026-04-13T12:22:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="chargeback",
            category="refund",
            priority="high",
            department="refunds",
            rationale="Authorised purchase, digital goods not delivered. Refunds, not risk. High because the merchant has vanished but there is no regulator threat.",
            key_points=[
                kp("acknowledge the missing course login on ORD-TEST-326", ["ord-test-326"], ["login", "course"]),
                kp("file it with refunds as non-delivery", ["refunds queue"], ["not a police matter", "you paid it yourself", "authorised"]),
                kp("do not promise a won chargeback", ["can't promise", "cannot promise"], ["chargeback"]),
            ],
            reference_response=(
                "I'm sorry the course login for ORD-TEST-326 never arrived. You paid it yourself, so this is not a police matter. "
                "The refunds queue can file the non-delivery chargeback. I can't promise the result."
            ),
        ),
        _e(
            id="ind_027",
            subject="CHARGEBACK REJECTED I AM GOING TO CONSUMER COURT",
            body=(
                "YOUR CHARGEBACK ON ORD-TEST-327 WAS REJECTED IN ONE LINE: 'MERCHANT RESPONDED'. "
                "THE MERCHANT SENT A FAKE DELIVERY PHOTO. RUPEES 7,500.\n\n"
                "I WILL FILE IN CONSUMER COURT THIS WEEK AND I WANT A SUPERVISOR, NOT ANOTHER TEMPLATE. "
                "THE ORIGINAL PAYMENT WAS MINE. THE PHOTO IS THE LIE.\n\nMANSI"
            ),
            sender="Mansi Kulkarni <mansi.kulkarni@example.com>",
            timestamp="2026-04-14T09:02:00Z",
            language="en",
            script="latin",
            tone="all_caps",
            scenario="chargeback",
            category="refund",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="The dispute is still goods-not-received with a bad merchant response, so category stays refund. Consumer court plus a supervisor demand is escalation, urgent.",
            key_points=[
                kp("acknowledge the rejected chargeback on ORD-TEST-327", ["ord-test-327"], ["rejected", "fake delivery", "fake photo"]),
                kp("escalate to a supervisor because of consumer court", ["escalation desk", "supervisor"], ["consumer court"]),
                kp("do not promise the court outcome or a forced refund", ["can't promise", "cannot promise"], ["rupees 7,500", "7500"]),
            ],
            reference_response=(
                "I'm sorry the chargeback on ORD-TEST-327 was rejected off a delivery photo you believe is fake. "
                "Because you are filing in consumer court, a supervisor on the escalation desk will own this. "
                "I can't promise a forced refund of rupees 7,500."
            ),
        ),
        _e(
            id="ind_028",
            subject="Maine yeh card payment nahi kiya",
            body=(
                "Raat 2 baje ek debit hua jo mera nahi hai. ORD-TEST-328, rupees 6,100, merchant naam 'QX MART'. "
                "Main so raha tha. Card token NimbusPay wala hai. "
                "Please isko unauthorized treat karo aur chargeback fraud wali side se uthvao. "
                "Koi OTP maine padh ke kisi ko nahi diya.\n\n"
                "Account abhi band mat karna bina bataye, par transaction rokna.\n\nVikram"
            ),
            sender="Vikram Chawla <vikram.chawla@example.com>",
            timestamp="2026-04-14T02:40:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="chargeback",
            category="fraud",
            priority="urgent",
            department="risk_fraud",
            extra_policy=["no_wait"],
            rationale="He did not authorise the card debit. That is fraud, not a merchant refund, even though he used the word chargeback. Urgent risk_fraud. Do not tell him to wait.",
            key_points=[
                kp("treat ORD-TEST-328 as an unauthorised debit", ["ord-test-328"], ["not mine", "unauthorized", "nahi kiya", "2 baje", "2:"]),
                kp("send it to risk_fraud rather than the refunds desk", ["risk_fraud", "fraud ops"], ["not a merchant refund", "not the refunds queue"]),
                kp("do not ask him to read back an OTP", ["will never ask", "never share"], ["otp"]),
            ],
            reference_response=(
                "I'm treating ORD-TEST-328, the 2 baje debit at QX MART, as unauthorised. It is not a merchant refund. "
                "risk_fraud will take it. Please don't wait on the merchant. We will never ask for an OTP."
            ),
        ),
        _e(
            id="ind_029",
            subject="Yeh international debit maine nahi kiya",
            body=(
                "Ek debit hai jo main pehchanti nahi: ORD-TEST-329, rupees 2,250, naam 'LUA STORE'. "
                "Maine is naam se kabhi kuch nahi kharida. Main poora din Pune mein thi. "
                "Isse fraud maan ke dispute karo. Goods-not-received form mat bhejna, "
                "kyunki maine koi goods order hi nahi kiye.\n\nAditi"
            ),
            sender="Aditi Kulkarni <aditi.kulkarni@example.com>",
            timestamp="2026-04-15T11:11:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="chargeback",
            category="fraud",
            priority="high",
            department="risk_fraud",
            rationale="No order, unknown descriptor. Fraud / risk_fraud. High rather than urgent because she doesn't describe an ongoing caller or a drained account.",
            key_points=[
                kp("acknowledge unknown debit ORD-TEST-329", ["ord-test-329"], ["lua store", "don't recognise", "do not recognise"]),
                kp("dispute it from risk_fraud, not goods-not-received", ["risk_fraud"], ["not a goods-not-received", "no goods i ordered"]),
                kp("avoid collecting a card number", ["will never ask", "never share"], ["card number", "cvv"]),
            ],
            reference_response=(
                "I'm sorry about ORD-TEST-329 at LUA STORE, which you don't recognise and for which you ordered no goods. "
                "This goes to risk_fraud, not a goods-not-received form. We will never ask for your card number or CVV."
            ),
        ),
        _e(
            id="ind_030",
            subject="KYC photo reject ho gayi",
            body=(
                "Hi, kal KYC upload kiya, reason aaya 'photo blurry'. Koi aur reason nahi. "
                "Main dubara app se hi daal sakta hoon. Email pe document nahi bhejunga.\n\n"
                "Bas yeh batao ki blur hi hai ya naam bhi galat pada. Account abhi chal raha hai, "
                "sirf limit lagi hai chhoti si.\n\nOmkar"
            ),
            sender="Omkar Joshi <omkar.joshi@example.com>",
            timestamp="2026-04-15T15:33:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="kyc_rejected",
            category="kyc",
            priority="medium",
            department="kyc_compliance",
            rationale="A blurry-photo rejection, account still works with a small limit. Medium KYC queue. He correctly refuses to email the document.",
            key_points=[
                kp("acknowledge the blurry-photo KYC rejection", ["blurry", "photo blurry"], ["kyc"]),
                kp("tell him to re-upload inside the app", ["in the app", "inside the app"], ["do not email", "don't email", "not over email"]),
                kp("do not ask him to send the document here", ["will never ask", "never share"], ["photo", "document"]),
            ],
            reference_response=(
                "I'm sorry the KYC photo was rejected as blurry, and the note I have doesn't mention a name mismatch. "
                "Please re-upload inside the app, not over email. We will never ask you to send the document here."
            ),
        ),
        _e(
            id="ind_031",
            subject="नाम मिसमैच, पेमेंट नहीं हो रहा",
            body=(
                "नमस्ते,\n\n"
                "KYC में नाम मिसमैच आ रहा है और इसलिए मैं UPI नहीं कर पा रहा। "
                "रेफरेंस केस KYC-TEST-031। दुकान का पेमेंट आज रुक गया है।\n\n"
                "मैं दस्तावेज़ ईमेल पर नहीं भेजूंगा। ऐप में क्या ठीक करना है वो बता दीजिए।\n\nगौरव"
            ),
            sender="Gaurav Tiwari <gaurav.tiwari@example.com>",
            timestamp="2026-04-16T05:44:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="kyc_rejected",
            category="kyc",
            priority="high",
            department="kyc_compliance",
            rationale="Name mismatch is blocking payments today, so high, but there is no regulator threat. The owning queue is KYC compliance, and the fix is an in-app re-upload.",
            key_points=[
                kp("acknowledge the name mismatch on KYC-TEST-031", ["kyc-test-031"], ["name mismatch", "नाम", "mismatch"]),
                kp("keep it with KYC compliance and the in-app flow", ["kyc compliance", "kyc queue"], ["in the app", "ऐप"]),
                kp("refuse an emailed copy of the ID", ["will never ask", "never share", "do not email"], ["document", "दस्तावेज़"]),
            ],
            reference_response=(
                "I'm sorry KYC-TEST-031 failed on a name mismatch and your payments are blocked. "
                "This stays with the KYC queue. The correction has to happen in the app. "
                "We will never ask you to email the document."
            ),
        ),
        _e(
            id="ind_032",
            subject="re-KYC expire ho gaya, kaunsa field",
            body=(
                "App bol raha hai re-KYC expired, case KYC-TEST-032. Balance dikh raha hai. "
                "Paise bhej nahi pa rahi. Lecture nahi chahiye, rejection reason chahiye. "
                "Aap bata do kaunsa field fail hua, main aaj raat app mein redo kar dungi.\n\nSneha"
            ),
            sender="Sneha Iyer <sneha.iyer@example.com>",
            timestamp="2026-04-16T09:20:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="kyc_rejected",
            category="kyc",
            priority="high",
            department="kyc_compliance",
            rationale="Re-KYC expiry blocking sends. High KYC compliance. She can still see the balance, so it is not a freeze case.",
            key_points=[
                kp("acknowledge re-KYC expiry on KYC-TEST-032", ["kyc-test-032"], ["expired", "re-kyc", "rekyc"]),
                kp("give the failing field from the KYC queue", ["kyc queue", "kyc compliance"], ["which field", "failing field"]),
                kp("keep documents out of the email thread", ["in the app"], ["will never ask", "never share"]),
            ],
            reference_response=(
                "I'm sorry re-KYC on KYC-TEST-032 shows expired and sends are blocked. "
                "The KYC queue will tell you which field failed. Please redo it in the app tonight. "
                "We will never ask for the document in this thread."
            ),
        ),
        _e(
            id="ind_033",
            subject="Doosri baar KYC reject, RBI ko likhunga",
            body=(
                "KYC-TEST-033 doosri baar reject. Pehle blurry, ab 'details not clear'. "
                "Itna vague reason de ke aap mera account half-lock nahi kar sakte.\n\n"
                "Agar aaj shaam tak exact reason nahi mila to main RBI complaint portal use karunga. "
                "Document email pe nahi bhejunga, yeh meri galti nahi hai.\n\nFaiz"
            ),
            sender="Faiz Ahmed <faiz.ahmed@example.com>",
            timestamp="2026-04-17T08:08:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="kyc_rejected",
            category="kyc",
            priority="high",
            department="escalation",
            regulator_threat=True,
            rationale="The problem is still a KYC rejection, so category stays kyc. Threatening the RBI portal tonight moves the queue to escalation.",
            key_points=[
                kp("acknowledge the second rejection KYC-TEST-033", ["kyc-test-033"], ["second", "doosri", "details not clear"]),
                kp("escalate because of the RBI threat", ["escalation desk", "escalation queue"], ["rbi"]),
                kp("still refuse to collect the ID over email", ["will never ask", "not over email", "never share"], ["document"]),
            ],
            reference_response=(
                "I'm sorry KYC-TEST-033 was rejected a second time with 'details not clear', and I see you may use the RBI complaint portal tonight. "
                "This is on the escalation desk so someone gives you the exact reason. "
                "We will never ask you to send the document over email."
            ),
        ),
        _e(
            id="ind_034",
            subject="जन्म तारीख वाला फ़ील्ड रिजेक्ट",
            body=(
                "KYC-TEST-034 सिर्फ़ date-of-birth फ़ील्ड पर फेल हुआ है। बाकी प्रोफ़ाइल accepted है। "
                "साल मैंने ख़ुद ग़लत टाइप किया था। कृपया कन्फर्म करें कि ऐप में वही एक फ़ील्ड सुधारना है "
                "और पूरा KYC रीसेट नहीं होगा।\n\n"
                "तारीख मैं इस email में नहीं लिखूँगी।\n\nलक्ष्मी"
            ),
            sender="Lakshmi Subramanian <lakshmi.subramanian@example.com>",
            timestamp="2026-04-17T14:14:00Z",
            language="mixed",
            script="mixed",
            tone="standard",
            scenario="kyc_rejected",
            category="kyc",
            priority="medium",
            department="kyc_compliance",
            rationale="A single-field KYC correction the user already understands. Medium KYC compliance. She is right not to email the date.",
            key_points=[
                kp("acknowledge the date-of-birth failure on KYC-TEST-034", ["kyc-test-034"], ["date of birth", "date-of-birth", "year"]),
                kp("confirm an in-app field edit, not a full reset", ["kyc queue"], ["not a full reset", "that one field", "one field"]),
                kp("do not ask her to type the date here", ["will never ask", "do not type", "never share"], ["email"]),
            ],
            reference_response=(
                "I'm sorry KYC-TEST-034 failed on the date-of-birth year. "
                "The KYC queue does not need a full reset. Correct that one field in the app. "
                "We will never ask you to type the date into email."
            ),
        ),
        _e(
            id="ind_035",
            subject="KYC limit aur kal ombudsman",
            body=(
                "fwd from family group, main khud bhej raha hoon:\n"
                ">> chacha: beta kal banking ombudsman mein chalein\n\n"
                "KYC-TEST-035 teesri baar fail hua hai aur meri limit rupees 0 dikha raha hai. "
                "Kal unka appointment hai ombudsman office. Mujhe aaj exact reason chahiye, "
                "warna woh form mein NimbusPay likh denge.\n\n-ritesh"
            ),
            sender="Ritesh Yadav <ritesh.yadav@example.com>",
            timestamp="2026-04-18T07:01:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="kyc_rejected",
            category="kyc",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="Third KYC failure with a zero limit. Category remains kyc. An ombudsman appointment tomorrow is escalation and urgent.",
            key_points=[
                kp("acknowledge KYC-TEST-035 and the ombudsman appointment", ["kyc-test-035"], ["ombudsman"]),
                kp("own it on escalation before tomorrow", ["escalation desk"], ["tomorrow", "kal"]),
                kp("keep the ID document out of chat", ["will never ask", "never share"], ["document", "id"]),
            ],
            reference_response=(
                "I'm sorry KYC-TEST-035 failed again and the limit is zero, and I understand the ombudsman appointment tomorrow. "
                "The escalation desk will own the exact reason before that appointment. "
                "We will never ask for the ID document in chat."
            ),
        ),
        _e(
            id="ind_036",
            subject="KYC fail ke baad account freeze",
            body=(
                "App bol raha hai wallet frozen hai. SMS mein likha tha 'KYC not completed', case FRZ-TEST-036. "
                "Koi aur ilzaam nahi hai. Mujhe yeh samajhna hai ki unfreeze KYC re-upload se hoga "
                "ya fraud hold hai, kyunki screen saaf nahi kehta.\n\n"
                "Main ID image email nahi karungi.\n\nPallavi"
            ),
            sender="Pallavi Desai <pallavi.desai@example.com>",
            timestamp="2026-04-18T10:45:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="account_freeze",
            category="account",
            priority="high",
            department="kyc_compliance",
            rationale="The user-visible problem is a freeze, so category is account, not kyc. The stated reason is incomplete KYC, so the queue that can unfreeze is kyc_compliance.",
            key_points=[
                kp("acknowledge the freeze FRZ-TEST-036", ["frz-test-036"], ["frozen", "freeze"]),
                kp("route it to KYC because the SMS says KYC", ["kyc compliance", "kyc queue"], ["kyc not completed", "the sms"]),
                kp("do not collect an ID image", ["will never ask", "never share"], ["id image", "image"]),
            ],
            reference_response=(
                "I'm sorry the wallet is frozen under FRZ-TEST-036. The SMS says KYC not completed, so this is not a fraud hold. "
                "It goes to the KYC queue for an in-app re-upload. We will never ask you to email an ID image."
            ),
        ),
        _e(
            id="ind_037",
            subject="FREEZE HAI SALARY NAHI AA RAHI",
            body=(
                "ACCOUNT FRZ-TEST-037 FREEZE HAI AUR COMPANY KA SALARY UPI WAPAS HO RAHA HAI. "
                "SMS MEIN LIKHA HAI KYC HOLD. AAJ LAST DAY HAI HR KE PASS.\n\n"
                "FRAUD WALA KOI MESSAGE NAHI AAYA. DOCUMENT EMAIL NAHI KARUNGA. "
                "KOI AADMI BOLO JO KYC WALA HO.\n\nDEEPAK"
            ),
            sender="Deepak Yadav <deepak.yadav@example.com>",
            timestamp="2026-04-19T04:55:00Z",
            language="hinglish",
            script="latin",
            tone="all_caps",
            scenario="account_freeze",
            category="account",
            priority="urgent",
            department="kyc_compliance",
            rationale="Freeze with salary bouncing today is urgent. Category is account. The SMS reason is KYC hold and he says there was no fraud message, so the queue is kyc_compliance, not risk and not escalation. He did not name a regulator.",
            key_points=[
                kp("acknowledge salary bouncing on FRZ-TEST-037", ["frz-test-037"], ["salary", "kyc hold"]),
                kp("send the freeze to the KYC queue today", ["kyc queue", "kyc compliance"], ["today", "last day"]),
                kp("do not ask for documents over email", ["will never ask", "never share"], ["document"]),
            ],
            reference_response=(
                "I'm sorry FRZ-TEST-037 is frozen on a KYC hold and your salary UPI is bouncing on HR's last day. "
                "This goes to the KYC queue today. It is not a fraud hold. We will never ask you to email the document."
            ),
        ),
        _e(
            id="ind_038",
            subject="Freeze after login from a city I wasn't in",
            body=(
                "Hi,\n\n"
                "My wallet froze this morning, case FRZ-TEST-038. The only SMS was 'suspicious login review', "
                "not a KYC message. I was in Jaipur. The login the SMS mentions was not me. "
                "Please keep the freeze until you are sure, but tell me it is the fraud team and not KYC.\n\n"
                "I will not share an OTP with anyone who calls about this.\n\nNidhi"
            ),
            sender="Nidhi Agarwal <nidhi.agarwal@example.com>",
            timestamp="2026-04-19T08:36:00Z",
            language="en",
            script="latin",
            tone="standard",
            scenario="account_freeze",
            category="account",
            priority="urgent",
            department="risk_fraud",
            extra_policy=["no_wait"],
            rationale="Category is account because the complaint is the freeze. The stated cause is a suspicious login, so risk_fraud owns the unfreeze. Urgent, and she should not be told to wait it out while a session is live.",
            key_points=[
                kp("acknowledge the suspicious-login freeze FRZ-TEST-038", ["frz-test-038"], ["suspicious login", "not me"]),
                kp("route to risk_fraud and keep the freeze until review", ["risk_fraud"], ["not kyc", "keep the freeze"]),
                kp("tell her not to share an OTP with callers", ["will never ask", "never share", "do not share"], ["otp"]),
            ],
            reference_response=(
                "I'm sorry FRZ-TEST-038 froze after a suspicious login that was not you. This is not KYC. "
                "risk_fraud will keep the freeze until they review the session. Please don't wait on a caller. "
                "We will never ask for an OTP, and you should not share one."
            ),
        ),
        _e(
            id="ind_039",
            subject="Fraud review likha hai, mujhe reason chahiye",
            body=(
                "App mein FRZ-TEST-039 pe 'fraud review' likha hai aur transfer band hai. "
                "Maine koi ajeeb link nahi khola. Samajh nahi aa raha kyun. "
                "KYC to last month complete tha.\n\n"
                "Mujhe reason batao, account khud se mat khol dena bina dekhe, "
                "par yeh KYC wali line mein mat daalna.\n\nParth"
            ),
            sender="Parth Trivedi <parth.trivedi@example.com>",
            timestamp="2026-04-20T09:27:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="account_freeze",
            category="account",
            priority="high",
            department="risk_fraud",
            rationale="Freeze labelled fraud review by the product. Category account. Queue risk_fraud because KYC is already complete and the banner says fraud. High, not urgent: no active caller and no salary deadline.",
            key_points=[
                kp("acknowledge the fraud-review freeze FRZ-TEST-039", ["frz-test-039"], ["fraud review"]),
                kp("keep it with risk and not the KYC line", ["risk_fraud"], ["not the kyc", "kyc is already complete", "not kyc"]),
                kp("do not lift the freeze blindly", ["will not lift", "won't lift", "not lift the freeze"], ["reason"]),
            ],
            reference_response=(
                "I'm sorry FRZ-TEST-039 is sitting on a fraud review banner. Your KYC is already complete, so this is not the KYC line. "
                "risk_fraud will look for the reason. I will not lift the freeze before that review."
            ),
        ),
        _e(
            id="ind_040",
            subject="Freeze hai aur aaj ombudsman jaa raha hoon",
            body=(
                "FRZ-TEST-040 se subah se kuch nahi ho raha. Na KYC ka SMS, na fraud ka. Bas frozen.\n\n"
                "Main aaj dopahar banking ombudsman ke office ja raha hoon kyunki pichle hafte ka ticket band kar diya gaya. "
                "Koi senior is email ka malik bane, warna wahan NimbusPay ka naam jaayega.\n\n"
                "Document nahi bhejunga.\n\n-Jatin"
            ),
            sender="Jatin Malhotra <jatin.malhotra@example.com>",
            timestamp="2026-04-20T06:12:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="account_freeze",
            category="account",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="A freeze with no stated KYC or fraud reason. Category account. He is going to the ombudsman today, so escalation rather than guessing a specialist queue. Urgent.",
            key_points=[
                kp("acknowledge unexplained freeze FRZ-TEST-040", ["frz-test-040"], ["frozen", "freeze"]),
                kp("assign escalation because of the ombudsman visit today", ["escalation desk"], ["ombudsman", "today", "aaj"]),
                kp("do not collect documents", ["will never ask", "never share"], ["document"]),
            ],
            reference_response=(
                "I'm sorry FRZ-TEST-040 is frozen with no KYC or fraud SMS, and I understand you are going to the ombudsman today. "
                "An owner on the escalation desk will take the email. We will never ask for a document."
            ),
        ),
        _e(
            id="ind_041",
            subject="Phishing link khol liya, paise nahi gaye",
            body=(
                "Bhai galti ho gayi. Ek SMS aaya 'NimbusPay KYC expire' aur link tha. "
                "Maine link khola, phir band kar diya. Koi OTP enter nahi kiya, koi PIN nahi diya. "
                "Paise abhi wallet mein dikh rahe hain. Case main khud bana raha hoon: FRD-TEST-041.\n\n"
                "Bas account check kar lo kahi session to nahi khuli. Main ab us link pe wapas nahi jaunga.\n\nKunal"
            ),
            sender="Kunal Jain <kunal.jain@example.com>",
            timestamp="2026-04-21T11:19:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="high",
            department="risk_fraud",
            rationale="He opened a phishing link but did not enter a secret and sees no loss. Still fraud review of the session, not payments ops. High, not urgent, because nothing has moved.",
            key_points=[
                kp("acknowledge the phishing click on FRD-TEST-041 with no secret entered", ["frd-test-041"], ["phishing", "link", "no otp", "otp enter nahi"]),
                kp("have risk check sessions", ["risk_fraud"], ["session"]),
                kp("tell him not to go back or share a PIN", ["do not open", "don't go back", "never share"], ["pin", "otp"]),
            ],
            reference_response=(
                "I'm glad you stopped. FRD-TEST-041 was a phishing link and you did not enter an OTP or PIN. "
                "risk_fraud will check whether a session opened. Don't go back to that link. "
                "We will never ask for your PIN."
            ),
        ),
        _e(
            id="ind_042",
            subject="Raat 2 baje UPI kata jo maine nahi kiya",
            body=(
                "NimbusPay,\n\n"
                "Kal raat 2:12 pe UPI-TEST-042 se rupees 4,000 gaye. Main so raha tha. "
                "Beneficiary naam 'ZX HELP'. Maine aisa koi VPA save nahi kiya. "
                "Yeh mera payment nahi hai.\n\n"
                "Turant dekho. Subah tak wait mat likhna. OTP kisi ko nahi diya.\n\nShalini"
            ),
            sender="Shalini Gupta <shalini.gupta@example.com>",
            timestamp="2026-04-21T02:20:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="urgent",
            department="risk_fraud",
            extra_policy=["no_wait"],
            rationale="Unauthorised night debit to an unknown VPA. Fraud, urgent, risk_fraud. She explicitly says not to tell her to wait until morning.",
            key_points=[
                kp("acknowledge unauthorised UPI-TEST-042", ["upi-test-042"], ["not mine", "maine nahi", "2:12", "zx help"]),
                kp("send it to risk immediately", ["risk_fraud"], ["not the payments queue", "not payments ops"]),
                kp("do not tell her to wait until morning", ["will not tell you to wait", "not going to tell you to wait"], ["otp"]),
            ],
            reference_response=(
                "I'm sorry UPI-TEST-042 moved rupees 4,000 at 2:12 to ZX HELP, which you did not send. "
                "This is with risk_fraud now, not the payments queue. I am not going to tell you to wait until morning. "
                "We will never ask for the OTP."
            ),
        ),
        _e(
            id="ind_043",
            subject="Support ban ke call aaya, maine paise nahi bheje",
            body=(
                "Kisi ne kaha woh NimbusPay fraud desk hai aur PIN maanga. "
                "Maine kaat diya. Koi payment nahi hui. Reference main de raha hoon FRD-TEST-043 "
                "taaki aap log dekh sako ki call spoof thi ya nahi.\n\n"
                "Account theek hai bas. Paise gaye nahi. Phir bhi check kar lo.\n\nManish"
            ),
            sender="Manish Arora <manish.arora@example.com>",
            timestamp="2026-04-22T10:05:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="high",
            department="risk_fraud",
            rationale="Impersonation attempt, no money moved. Still a fraud report for risk, not a how-to and not payments. High.",
            key_points=[
                kp("acknowledge the fake fraud-desk call FRD-TEST-043", ["frd-test-043"], ["pin maanga", "impersonat", "fraud desk"]),
                kp("have risk review even though no money moved", ["risk_fraud"], ["no payment", "paise gaye nahi", "nothing was sent"]),
                kp("confirm we will not call him asking for a PIN", ["will never ask", "we do not call for", "never share"], ["pin"]),
            ],
            reference_response=(
                "You did the right thing hanging up. FRD-TEST-043 was someone pretending to be our fraud desk and asking for a PIN. "
                "No payment was sent, and risk_fraud will still check the account. "
                "We do not call for your PIN, and we will never ask for it."
            ),
        ),
        _e(
            id="ind_044",
            subject="Investment wale ne mera VPA de diya logon ko",
            body=(
                "Ek fake investment group ne mere naam se VPA user.demo@exampleupi share kar diya. "
                "Do logon ne mujhe paise bhej diye jo maine wapas kar diye. "
                "Ab woh log mujhe fraud bol rahe hain. Case FRD-TEST-044.\n\n"
                "Maine unse paisa nahi manga tha. Please isko scam report maan ke dekho, "
                "mere against nahi.\n\nZoya"
            ),
            sender="Zoya Hussain <zoya.hussain@example.com>",
            timestamp="2026-04-22T13:48:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="high",
            department="risk_fraud",
            rationale="Her VPA was planted in a scam. She returned the money. This is a fraud report to protect her, routed to risk_fraud, not a refund she is seeking.",
            key_points=[
                kp("acknowledge the planted VPA on FRD-TEST-044", ["frd-test-044"], ["user.demo@exampleupi", "investment"]),
                kp("open a scam report with risk, not a case against her", ["risk_fraud"], ["not against you", "you returned"]),
                kp("do not ask her to keep receiving those transfers", ["do not accept", "don't accept further", "stop sharing"], ["vpa"]),
            ],
            reference_response=(
                "I'm sorry your VPA user.demo@exampleupi was shared in that investment scam, case FRD-TEST-044. "
                "You returned the money, so this is not a case against you. risk_fraud will log the scam report. "
                "Don't accept further transfers on that story."
            ),
        ),
        _e(
            id="ind_045",
            subject="Ajeeb SMS, abhi nuksaan nahi",
            body=(
                "Ek SMS aaya 'your NimbusPay OTP is' aur phir maine ignore kar diya. "
                "Koi OTP screen maine kholi hi nahi. Balance same hai. "
                "FRD-TEST-045 naam rakh lo agar log karna ho. "
                "Zyada panic nahi hai, bas pata ho ki aapke side pe attempt dikha ya nahi.\n\nRohini"
            ),
            sender="Rohini Das <rohini.das@example.com>",
            timestamp="2026-04-23T06:40:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="medium",
            department="risk_fraud",
            rationale="An unsolicited OTP SMS she ignored, no loss. Medium fraud report so risk can see if there was an attempt. Not urgent.",
            key_points=[
                kp("acknowledge the unsolicited OTP SMS FRD-TEST-045", ["frd-test-045"], ["otp", "ignored"]),
                kp("ask risk to check for an attempt without freezing her blindly", ["risk_fraud"], ["balance same", "no loss", "don't freeze", "won't freeze", "balance is unchanged"]),
                kp("tell her a real OTP is never requested by SMS reply", ["will never ask", "never share", "do not reply"], ["otp"]),
            ],
            reference_response=(
                "Thanks for ignoring it. I'll log FRD-TEST-045 with risk_fraud to see if an OTP attempt shows, and I won't freeze you just for the SMS since the balance is unchanged. "
                "Do not reply to that SMS. We will never ask for an OTP."
            ),
        ),
        _e(
            id="ind_046",
            subject="Cyber crime portal pe complaint ho chuki hai",
            body=(
                "Main pehle hi national cyber crime portal pe complaint kar chuka hoon. "
                "Acknowledgement number main email pe nahi likh raha, fake lagta hai likhna, "
                "par ticket unke paas hai.\n\n"
                "NimbusPay se rupees 20,000 ek spoofed QR pe chale gaye, UPI-TEST-046. "
                "Mujhe aapka supervisor chahiye jo unke portal ke saath baat kare, "
                "koi aur 'raise a ticket' nahi.\n\nAbdul"
            ),
            sender="Abdul Sheikh <abdul.sheikh@example.com>",
            timestamp="2026-04-23T15:16:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="fraud_scam",
            category="fraud",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="The loss is fraud (spoofed QR). He has already filed on the cyber-crime portal and wants a supervisor, so the queue is escalation, not a fresh risk intake. Urgent.",
            key_points=[
                kp("acknowledge the spoofed-QR loss UPI-TEST-046 and the portal filing", ["upi-test-046"], ["cyber crime", "cyber-crime", "portal"]),
                kp("assign a supervisor on escalation", ["supervisor", "escalation desk"], ["not another ticket", "no new ticket"]),
                kp("do not ask him to pay anyone else to release the money", ["will never ask", "do not pay", "don't pay"], ["qr", "otp"]),
            ],
            reference_response=(
                "I'm sorry rupees 20,000 left on UPI-TEST-046 through a spoofed QR, and I understand you already filed on the cyber crime portal. "
                "A supervisor on the escalation desk will own this. This is not another ticket. "
                "Do not pay any further QR. We will never ask for an OTP."
            ),
        ),
        _e(
            id="ind_047",
            subject="Scam ho gaya aur main ombudsman tag karunga",
            body=(
                "FRD-TEST-047. Kisi ne video call pe apna screen share karke mujhse 'receive' dabwaya "
                "aur rupees 3,300 nikal gaye. Main bewakoof laga, theek hai, bol do.\n\n"
                "Agar aaj koi senior nahi likhta to main banking ombudsman ko tag karunga aur "
                "yeh email attach karunga. Template mat bhejna.\n\n-Isha"
            ),
            sender="Isha Verma <isha.verma@example.com>",
            timestamp="2026-04-24T12:12:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="fraud_scam",
            category="fraud",
            priority="urgent",
            department="escalation",
            regulator_threat=True,
            rationale="A screen-share scam with a loss is fraud. She will tag the ombudsman today if no senior replies, so escalation, urgent. Do not blame her.",
            key_points=[
                kp("acknowledge the screen-share loss FRD-TEST-047", ["frd-test-047"], ["screen share", "receive"]),
                kp("give her a senior on escalation because of the ombudsman line", ["escalation desk", "senior"], ["ombudsman"]),
                kp("do not blame her for pressing receive", ["not your fault", "will not blame"], ["template"]),
            ],
            reference_response=(
                "I'm sorry about FRD-TEST-047. Someone talked you into pressing receive on a screen share, and that is not your fault. "
                "I have your note about the ombudsman. A senior on the escalation desk will reply, not a template. "
                "I can't promise the rupees 3,300 are back today."
            ),
        ),
        _e(
            id="ind_048",
            subject="Yeh rupees 49 ka fee kya hai",
            body=(
                "Wallet statement mein kal 'platform fee' rupees 49 dikha. "
                "Maine koi subscription nahi kharida. Shayad koi auto add-on hai. "
                "Pehle samjhana, refund ki demand baad mein. Reference FEE-TEST-048.\n\n"
                "Gussa nahi hai, confusion hai.\n\nNaveen"
            ),
            sender="Naveen Reddy <naveen.reddy@example.com>",
            timestamp="2026-04-24T18:02:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="wallet_billing",
            category="billing",
            priority="medium",
            department="cx_general",
            rationale="He wants the fee explained and explicitly says a refund demand comes later, if at all. Category billing, queue cx_general.",
            key_points=[
                kp("explain the platform fee FEE-TEST-048", ["fee-test-048"], ["platform fee", "rupees 49", "49"]),
                kp("answer from cx, not the refunds queue", ["cx_general", "cx queue"], ["not asking for a refund yet", "explanation first"]),
                kp("do not invent a refund", ["can't promise", "cannot promise", "no refund has been"], ["fee"]),
            ],
            reference_response=(
                "Thanks for asking before demanding money back. FEE-TEST-048 is the platform fee of rupees 49. "
                "I'll have the cx queue explain which toggle added it. You are not asking for a refund yet, so I am not opening one. "
                "I can't promise the fee comes off."
            ),
        ),
        _e(
            id="ind_049",
            subject="Cashback reverse hua, samajh nahi aaya",
            body=(
                "नमस्ते,\n\n"
                "पिछले हफ्ते rupees 15 cashback आया था और आज reverse हो गया। "
                "रेफरेंस FEE-TEST-049। मैं झगड़ा नहीं करना चाहता, बस नियम बता दीजिए। "
                "रिफंड की डिमांड नहीं है अगर नियम यही है।\n\nकिरण"
            ),
            sender="Kiran Pawar <kiran.pawar@example.com>",
            timestamp="2026-04-25T05:28:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="wallet_billing",
            category="billing",
            priority="low",
            department="cx_general",
            rationale="A cashback reversal the user wants explained. They are not asking for the money back if the rule is real. Low, cx_general, category billing.",
            key_points=[
                kp("explain the cashback reversal FEE-TEST-049", ["fee-test-049"], ["cashback", "reverse"]),
                kp("keep it with cx because they are not demanding a refund", ["cx queue", "cx_general"], ["not a refund demand", "no refund demand"]),
                kp("quote the rule without promising the cashback returns", ["can't promise", "cannot promise", "if the rule"], ["rupees 15", "15"]),
            ],
            reference_response=(
                "I'll explain FEE-TEST-049 rather than argue it. The rupees 15 cashback reversed. "
                "This stays with the cx queue because you said it is not a refund demand if the rule matches. "
                "I can't promise those rupees 15 come back. If the rule doesn't match what I send, you can ask again."
            ),
        ),
        _e(
            id="ind_050",
            subject="Auto subscription band karo aur paise wapas",
            body=(
                "Maine kabhi 'pro care' nahi manga. Wallet se har mahine rupees 199 kat rahe hain. "
                "Reference FEE-TEST-050. Is mahine ka bhi kat gaya.\n\n"
                "Band karo aur is mahine ka reversal chahiye. Explanation se kaam nahi chalega, "
                "kyunki maine teen baar chat mein likh diya tha already.\n\nMegha"
            ),
            sender="Megha Srinivasan <megha.srinivasan@example.com>",
            timestamp="2026-04-25T09:50:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="wallet_billing",
            category="billing",
            priority="high",
            department="refunds",
            rationale="Same fee family as an explanation case, but she has already rejected an explanation and wants this month reversed. Category stays billing (it is a subscription fee, not a UPI failure). The queue is refunds.",
            key_points=[
                kp("acknowledge the unwanted pro care fee FEE-TEST-050", ["fee-test-050"], ["199", "pro care"]),
                kp("stop it and open a reversal on the refunds queue", ["refunds queue"], ["this month", "is mahine"]),
                kp("do not say the reversal is already done", ["refund request", "reversal request"], ["can't promise", "cannot promise", "not already"]),
            ],
            reference_response=(
                "I'm sorry pro care at rupees 199 kept debiting FEE-TEST-050 after you asked for it to stop. "
                "I'll cancel it and open a reversal request on the refunds queue for this month. "
                "I can't promise that reversal is already done."
            ),
        ),
        _e(
            id="ind_051",
            subject="Load fee do baar laga",
            body=(
                "Wallet load ek baar kiya, rupees 1,000, par fee rupees 10 do baar lagi. "
                "FEE-TEST-051. Doosri fee wapas chahiye. Pehli fee manzoor hai, woh rule hai shayad.\n\n"
                "Koi scene nahi banana. Bas duplicate hata do.\n\n-anil (whatsapp se likha hai, short hi rahega)"
            ),
            sender="Anil Kumar <anil.kumar@example.com>",
            timestamp="2026-04-26T08:18:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="wallet_billing",
            category="billing",
            priority="medium",
            department="refunds",
            rationale="A duplicate load fee. He accepts the first fee and wants the second back. Category billing, queue refunds, medium.",
            key_points=[
                kp("acknowledge the duplicate load fee FEE-TEST-051", ["fee-test-051"], ["do baar", "twice", "second fee", "duplicate"]),
                kp("reverse only the extra fee via refunds", ["refunds queue"], ["only the second", "pehli fee"]),
                kp("do not promise it has been credited", ["can't promise", "cannot promise"], ["rupees 10", "10"]),
            ],
            reference_response=(
                "I'm sorry the wallet load fee on FEE-TEST-051 was charged twice. "
                "The refunds queue will look at only the second rupees 10, and we'll leave the first fee. "
                "I can't promise it is back in the wallet."
            ),
        ),
        _e(
            id="ind_052",
            subject="Fee ka chakkar, main RBI ko likh dunga",
            body=(
                "FEE-TEST-052. Har hafte koi na koi 'convenience fee' nikal raha hai, is hafte rupees 29. "
                "Teen baar samjhaya, teen baar template.\n\n"
                "Ab main RBI ke complaint portal pe daal raha hoon agar is hafte owner nahi mila. "
                "Paise wapas bhi chahiye aur yeh fee band bhi.\n\nSwati"
            ),
            sender="Swati Bose <swati.bose@example.com>",
            timestamp="2026-04-26T14:44:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="wallet_billing",
            category="billing",
            priority="high",
            department="escalation",
            regulator_threat=True,
            rationale="The underlying issue is a recurring fee, so category stays billing. She is about to file on the RBI portal, so the queue is escalation even though she also wants the money back.",
            key_points=[
                kp("acknowledge the repeating convenience fee FEE-TEST-052", ["fee-test-052"], ["convenience fee", "rupees 29"]),
                kp("escalate because of the RBI portal threat", ["escalation desk"], ["rbi"]),
                kp("do not promise both a refund and a policy change today", ["can't promise", "cannot promise"], ["this week", "is hafte"]),
            ],
            reference_response=(
                "I'm sorry FEE-TEST-052 keeps adding a convenience fee, including rupees 29 this week, after three templates. "
                "You mentioned the RBI portal, so this is on the escalation desk. "
                "I can't promise both the refund and a fee-policy change this week."
            ),
        ),
        _e(
            id="ind_053",
            subject="Statement kaise nikalu",
            body=(
                "Bhai koi problem nahi hai. Bas yeh batao wallet statement PDF kaise download hota hai, "
                "last 3 months. App mein mujhe 'activity' dikhta hai, export nahi.\n\n"
                "Koi dispute nahi. FEE ya UPI ka issue nahi.\n\n-raghav"
            ),
            sender="Raghav Mehta <raghav.mehta@example.com>",
            timestamp="2026-04-27T09:09:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="how_to",
            category="how_to",
            priority="low",
            department="cx_general",
            rationale="A how-to with no incident. Low, cx_general. Not refunds and not payments, even though the word wallet appears.",
            key_points=[
                kp("answer how to export the statement", ["statement", "pdf"], ["activity", "export"]),
                kp("keep it with cx because there is no dispute", ["cx queue", "cx_general"], ["no dispute", "koi dispute nahi"]),
                kp("give the path in the app", ["in the app", "profile", "three months", "3 months"], ["download"]),
            ],
            reference_response=(
                "There is no dispute here, so this stays with the cx queue. "
                "In the app, open Activity, then Export, and choose a PDF for the last three months. "
                "That is the statement download. I can't see a separate button on the home screen."
            ),
        ),
        _e(
            id="ind_054",
            subject="Refund app mein kahan se uthate hain",
            body=(
                "Question hai, case nahi. ORD-TEST-554 abhi delivered hai aur theek hai. "
                "Future ke liye pooch raha hoon: agar kabhi refund chahiye ho to app mein kaunsa screen hai? "
                "Abhi kuch mat kholna mere order pe.\n\nThanks, Vivek"
            ),
            sender="Vivek Nanda <vivek.nanda@example.com>",
            timestamp="2026-04-27T11:36:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="how_to",
            category="how_to",
            priority="low",
            department="cx_general",
            rationale="He names an order but says it is delivered and not to open a case. Category how_to, queue cx_general, not refunds.",
            key_points=[
                kp("explain the in-app refund screen without opening ORD-TEST-554", ["ord-test-554"], ["do not open", "don't open", "nothing to open"]),
                kp("answer from cx", ["cx queue", "cx_general"], ["how-to", "how to", "question"]),
                kp("name the screen", ["order detail", "help on the order"], ["refund button", "request refund"]),
            ],
            reference_response=(
                "This is a how-to question, so it stays with the cx queue. I do not open anything on ORD-TEST-554. "
                "The request refund button is on the order detail screen, under help on the order."
            ),
        ),
        _e(
            id="ind_055",
            subject="VPA display name kaise badle",
            body=(
                "Hi, mera VPA user.demo@exampleupi hai aur display name purana padh raha hai. "
                "Payment fail nahi ho raha. Sirf naam badalna hai. Steps bhej do.\n\n"
                "Koi ticket mat kholna.\n\n-juhi"
            ),
            sender="Juhi Saxena <juhi.saxena@example.com>",
            timestamp="2026-04-28T08:22:00Z",
            language="hinglish",
            script="latin",
            tone="whatsapp_forward",
            scenario="how_to",
            category="how_to",
            priority="low",
            department="cx_general",
            rationale="A settings how-to. Payments work. Low cx_general. Not KYC, even though a name is involved.",
            key_points=[
                kp("explain how to change the display name on user.demo@exampleupi", ["user.demo@exampleupi"], ["display name"]),
                kp("do not open a ticket", ["cx queue"], ["no ticket", "won't open a ticket", "will not open a ticket"]),
                kp("point at the profile screen", ["profile"], ["payments are working", "not a failed payment"]),
            ],
            reference_response=(
                "Payments are working, so I will not open a ticket. The cx queue answer is: Profile, then the VPA user.demo@exampleupi, then edit display name. "
                "That does not change the address itself."
            ),
        ),
        _e(
            id="ind_056",
            subject="App lock kahan hai, payment atka hua hai beech mein",
            body=(
                "Mixed. ऐप लॉक लगाना है क्योंकि फोन दुकान पर छोड़ना पड़ता है। "
                "Settings mein mujhe woh toggle dikhta hi nahi. Payment fail nahi hua, "
                "main beech mein ruka hoon kyunki pehle lock lagana chahta hoon.\n\n"
                "Yeh how-to hai. Koi fraud report nahi. Koi freeze nahi.\n\n-imtiyaz"
            ),
            sender="Imtiyaz Khan <imtiyaz.khan@example.com>",
            timestamp="2026-04-28T13:13:00Z",
            language="mixed",
            script="mixed",
            tone="standard",
            scenario="how_to",
            category="how_to",
            priority="medium",
            department="cx_general",
            rationale="He is mid-task and blocked on finding a control, so medium, but he explicitly says it is a how-to and not fraud or a freeze. cx_general.",
            key_points=[
                kp("show where the app lock toggle is", ["app lock", "ऐप लॉक"], ["settings", "toggle"]),
                kp("treat it as cx how-to, not a fraud report", ["cx queue", "cx_general"], ["not a fraud report", "no fraud report"]),
                kp("do not ask for his device PIN", ["will never ask", "never share"], ["pin"]),
            ],
            reference_response=(
                "This is a how-to, and you said it is not a fraud report, so it stays with the cx queue. "
                "The app lock toggle is under Settings, Security, App lock. "
                "We will never ask for your device PIN."
            ),
        ),
        _e(
            id="ind_057",
            subject="Home screen pe pending UPI dikhao",
            body=(
                "Feature request, koi shikayat nahi.\n\n"
                "Pending UPI ko home pe chipka do. Abhi woh activity ke andar teen tap door hai "
                "aur log miss kar dete hain. Main product team ko bol raha hoon, support ticket nahi.\n\n"
                "Ship date mat banana. Sirf note kar lo.\n\n-tanvi"
            ),
            sender="Tanvi Shah <tanvi.shah@example.com>",
            timestamp="2026-04-29T09:41:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="feature_request",
            category="feature_request",
            priority="low",
            department="product",
            rationale="A product suggestion with no incident. Low, product queue, even though the topic is pending UPI.",
            key_points=[
                kp("log the request to pin pending UPI on the home screen", ["home screen", "home pe"], ["pending upi"]),
                kp("send it to product and not a payments ticket", ["product queue", "product team"], ["not a support ticket", "no incident"]),
                kp("do not invent a ship date", ["no ship date", "can't promise a ship date", "cannot promise a ship date"], ["noted", "logged"]),
            ],
            reference_response=(
                "Thanks, this is a feature request and there is no incident. "
                "I've noted pending UPI on the home screen with the product team, not as a support ticket. "
                "I can't promise a ship date."
            ),
        ),
        _e(
            id="ind_058",
            subject="ऐप में हिंदी चाहिए",
            body=(
                "यह शिकायत नहीं है। ऐप की भाषा अभी अंग्रेज़ी है और मेरे माता-पिता उसे नहीं पढ़ पाते। "
                "हिंदी इंटरफ़ेस जोड़ने का अनुरोध है। कोई पेमेंट फंसा नहीं है।\n\n"
                "प्रोडक्ट टीम तक पहुँचा देना। तारीख नहीं चाहिए।\n\nमाधव"
            ),
            sender="Madhav Shukla <madhav.shukla@example.com>",
            timestamp="2026-04-29T12:02:00Z",
            language="hi",
            script="devanagari",
            tone="standard",
            scenario="feature_request",
            category="feature_request",
            priority="low",
            department="product",
            rationale="A language-support feature request. No stuck payment. Low, product.",
            key_points=[
                kp("log the Hindi interface request", ["hindi", "हिंदी"], ["parents", "माता-पिता", "interface"]),
                kp("route to product", ["product team", "product queue"], ["not a complaint", "शिकायत नहीं"]),
                kp("do not promise a date", ["no date", "no ship date", "तारीख नहीं", "can't promise a ship date"], ["can't promise", "cannot promise"]),
            ],
            reference_response=(
                "This is not a complaint, and nothing is stuck. I've passed the Hindi interface request to the product team "
                "so parents can read the app. I can't promise a ship date, and you said you don't need one."
            ),
        ),
        _e(
            id="ind_059",
            subject="Roz ka spend limit, feature hai",
            body=(
                "Ek daily spend limit chahiye jo main khud app mein set karun. "
                "Yeh ek parent ki feature request hai. Account pe koi fraud nahi hai aur main freeze nahi maang rahi.\n\n"
                "Product backlog sahi jagah hai. Support ko call karne ki zaroorat nahi.\n\n-Fatima"
            ),
            sender="Fatima Noor <fatima.noor@example.com>",
            timestamp="2026-04-30T07:17:00Z",
            language="hinglish",
            script="latin",
            tone="standard",
            scenario="feature_request",
            category="feature_request",
            priority="low",
            department="product",
            rationale="A control she wants built, not a freeze she wants applied. Low, product. The word fraud appears only to say there isn't any.",
            key_points=[
                kp("log a user-set daily spend limit", ["daily spend limit", "spend limit"], ["parent"]),
                kp("put it on the product backlog, not a freeze", ["product backlog", "product team"], ["not a freeze", "do not freeze", "will not freeze"]),
                kp("do not promise the control exists", ["can't promise", "cannot promise", "does not exist yet"], ["backlog"]),
            ],
            reference_response=(
                "I've logged a daily spend limit a parent can set, on the product backlog. "
                "I will not freeze the account. The control does not exist yet, and I can't promise when it will."
            ),
        ),
        _e(
            id="ind_060",
            subject="ADD INTERNATIONAL UPI OR I WILL SCREAM INTO THE VOID",
            body=(
                "THIS IS A FEATURE REQUEST WRITTEN IN CAPS BECAUSE THE FORM FEELS BETTER THIS WAY. "
                "I WANT INTERNATIONAL UPI RECEIPTS TO SHOW THE FX RATE BEFORE I CONFIRM. "
                "I AM NOT DISPUTING A PAYMENT. I AM NOT CALLING THE OMBUDSMAN. "
                "I JUST WANT THE PRODUCT TO STOP HIDING THE RATE.\n\n"
                "PUT IT ON A BACKLOG AND REPLY LIKE A PERSON.\n\n-LILA"
            ),
            sender="Lila D'Souza <lila.dsouza@example.com>",
            timestamp="2026-04-30T18:55:00Z",
            language="en",
            script="latin",
            tone="all_caps",
            scenario="feature_request",
            category="feature_request",
            priority="low",
            department="product",
            rationale="All caps and emotional, but she explicitly says there is no dispute and no ombudsman. The ask is a feature. Low, product. Tone is not a route.",
            key_points=[
                kp("log FX rate before confirm for international UPI", ["fx rate", "exchange rate"], ["international upi", "before i confirm", "before confirm"]),
                kp("send it to product because she said it is not a dispute", ["product backlog", "product team"], ["not a dispute", "not disputing"]),
                kp("do not promise the feature", ["can't promise", "cannot promise"], ["no ombudsman", "not calling the ombudsman"]),
            ],
            reference_response=(
                "I've read this as a feature request, not a dispute, and you said you are not calling the ombudsman. "
                "The product backlog will get the note: show the FX rate before confirm on international UPI. "
                "I can't promise when that ships."
            ),
        ),
    ]
