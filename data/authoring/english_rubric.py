"""Meaning-unit rubrics for the 30 English control emails.

Bodies stay in server/data.py until export copies them verbatim into
data/v1/english_control.jsonl. Labels here are the original hackathon
key-point strings. `all_of` is the v2 rubric: every cluster must match.

The first phrase of each cluster is the anchor the reference reply contains.
"""

from __future__ import annotations

# Each value is merged onto the original email at export time.
RUBRIC: dict[str, dict] = {
    "email_001": {
        "scenario": "invoice",
        "extra_policy": [],
        "rationale": "Single missing invoice, no hardship and no dispute. Low billing work.",
        "key_points": [
            {
                "label": "acknowledge missing invoice",
                "all_of": [["march invoice"], ["hasn't reached", "not received", "haven't received", "missing invoice"]],
            },
            {
                "label": "confirm account lookup",
                "all_of": [["acc-90421"], ["look up", "looked up", "looking up"]],
            },
            {
                "label": "provide delivery timeline",
                "all_of": [["resend the invoice", "send the invoice again"], ["today", "by tomorrow", "this business day"]],
            },
        ],
        "reference_response": (
            "I'm sorry your March invoice hasn't reached you. I'll look up account ACC-90421 "
            "and resend the invoice today."
        ),
    },
    "email_002": {
        "scenario": "crash",
        "extra_policy": [],
        "rationale": "Login crash blocks work after a named release. High technical, not a full outage.",
        "key_points": [
            {
                "label": "acknowledge crash issue",
                "all_of": [["crashes every time", "crash after login", "crashes on login"], ["v3.8.1", "windows 11"]],
            },
            {
                "label": "ask for crash logs",
                "all_of": [["crash log", "crash logs"], ["event viewer", "attach the log", "send the log"]],
            },
            {
                "label": "suggest workaround",
                "all_of": [["workaround"], ["compatibility mode", "previous version", "until the fix"]],
            },
            {
                "label": "escalate to engineering",
                "all_of": [["engineering"], ["logged a bug", "bug report", "filed with engineering"]],
            },
        ],
        "reference_response": (
            "I'm sorry the desktop app crashes every time you log in on Windows 11 after v3.8.1. "
            "Please send the crash log from Event Viewer if you have it. A workaround until the fix "
            "is to install the previous version and run it in compatibility mode. I've logged a bug "
            "with engineering."
        ),
    },
    "email_003": {
        "scenario": "pricing",
        "extra_policy": [],
        "rationale": "A prospect asking for plans. Low, general, no incident.",
        "key_points": [
            {
                "label": "provide pricing info",
                "all_of": [["pricing"], ["12 people", "team of 12", "small team"]],
            },
            {
                "label": "mention team tier",
                "all_of": [["team tier"], ["collaboration"]],
            },
            {
                "label": "offer demo or trial",
                "all_of": [["demo", "trial"], ["walk through", "trial link", "book a demo"]],
            },
        ],
        "reference_response": (
            "Thanks for looking at this for a small team of 12 people. I'll send our pricing, "
            "including the team tier with collaboration features, and a trial link so you can book a demo."
        ),
    },
    "email_004": {
        "scenario": "damaged_order",
        "extra_policy": [],
        "rationale": "Damaged delivery with a clear make-whole ask. Medium complaint, not a legal threat.",
        "key_points": [
            {
                "label": "apologize for damage",
                "all_of": [["cracked screen", "cracked"], ["order #7821", "7821"]],
            },
            {
                "label": "offer replacement or refund",
                "all_of": [
                    ["replacement", "replace the monitor"],
                    ["refund the order", "full refund", "refund of that order"],
                ],
            },
            {
                "label": "explain next steps",
                "all_of": [["prepaid return label", "return label"], ["ship the replacement", "carrier scans"]],
            },
        ],
        "reference_response": (
            "I'm sorry the monitor in order #7821 arrived with a cracked screen. "
            "We can send a replacement or refund the order, whichever you prefer. "
            "Next we'll email a prepaid return label and ship the replacement after the carrier scans it."
        ),
    },
    "email_005": {
        "scenario": "feature_request",
        "extra_policy": [],
        "rationale": "A polite feature ask with no outage. Low, product queue.",
        "key_points": [
            {
                "label": "thank for feedback",
                "all_of": [["thank you for the suggestion", "thanks for asking", "thank you for suggesting"], ["dark mode"]],
            },
            {
                "label": "confirm feature is noted",
                "all_of": [["logged the request", "noted the request", "on the request list"], ["dark mode"]],
            },
            {
                "label": "share roadmap status if possible",
                "all_of": [["roadmap"], ["no ship date", "not on the current roadmap", "can't promise a ship date"]],
            },
        ],
        "reference_response": (
            "Thank you for suggesting dark mode, especially for late work. I've logged the request. "
            "It is not on the current roadmap, so I can't promise a ship date, and I'll pass your note to product."
        ),
    },
    "email_006": {
        "scenario": "overcharge",
        "extra_policy": [],
        "rationale": "Unauthorised renewal amount, second billing failure. High billing, not a fraud claim.",
        "key_points": [
            {
                "label": "acknowledge overcharge",
                "all_of": [["$149", "149"], ["$99", "basic tier", "basic plan"]],
            },
            {
                "label": "confirm plan details",
                "all_of": [["basic tier", "basic plan"], ["did not upgrade", "not assume you upgraded", "without an upgrade"]],
            },
            {
                "label": "process refund",
                "all_of": [["$50 difference", "50 difference"], ["refund request", "submit a refund"]],
            },
            {
                "label": "explain what happened",
                "all_of": [["renewal"], ["higher amount", "second billing"]],
            },
        ],
        "reference_response": (
            "I'm sorry the renewal billed $149 instead of the $99 Basic tier. I will not assume you upgraded. "
            "I'll submit a refund request for the $50 difference; once approved, refunds usually take 5-7 business days. "
            "What happened is the renewal posted at the higher amount, and this is the second billing error on the account."
        ),
    },
    "email_007": {
        "scenario": "api_timeout",
        "extra_policy": [],
        "rationale": "Production 504s on a named endpoint for an enterprise account. High, not a total platform outage.",
        "key_points": [
            {
                "label": "acknowledge timeout issue",
                "all_of": [["504", "gateway timeout"], ["/v2/data/sync", "data/sync"]],
            },
            {
                "label": "check status page",
                "all_of": [["status page"], ["6am utc", "15%"]],
            },
            {
                "label": "provide incident update",
                "all_of": [["incident"], ["investigating", "no confirmed cause yet", "known issue"]],
            },
            {
                "label": "prioritize enterprise customer",
                "all_of": [["enterprise"], ["on-call", "priority queue"]],
            },
        ],
        "reference_response": (
            "I'm sorry you're seeing 504 gateway timeout errors on /v2/data/sync since about 6am UTC, "
            "on roughly 15% of calls. I've checked the status page and opened an incident; there is no confirmed cause yet. "
            "Because you're on Enterprise I've placed it with the on-call priority queue."
        ),
    },
    "email_008": {
        "scenario": "sso_setup",
        "extra_policy": [],
        "rationale": "Enterprise setup help, documentation drift. Medium technical, not an outage.",
        "key_points": [
            {
                "label": "acknowledge SSO setup need",
                "all_of": [["saml"], ["okta"]],
            },
            {
                "label": "offer guided setup session",
                "all_of": [["walk through", "setup session", "screen share"], ["current process"]],
            },
            {
                "label": "note documentation gap",
                "all_of": [["documentation", "docs"], ["screenshots", "outdated"]],
            },
        ],
        "reference_response": (
            "I'm sorry the SAML setup against Okta doesn't match the screenshots. The documentation is outdated. "
            "I can walk through the current process on a setup session this week."
        ),
    },
    "email_009": {
        "scenario": "account_lock",
        "extra_policy": ["no_wait"],
        "rationale": "Account disabled with a client presentation tomorrow. Urgent, and it leaves the tech queue for escalation.",
        "key_points": [
            {
                "label": "acknowledge urgency",
                "all_of": [["presentation tomorrow", "tomorrow"], ["temporarily disabled", "locked out"]],
            },
            {
                "label": "escalate immediately",
                "all_of": [["account-recovery", "recovery queue"], ["escalating this now", "escalating now"]],
            },
            {
                "label": "provide unlock steps",
                "all_of": [["backup code", "backup-code"], ["password form", "resetting my password"]],
            },
            {
                "label": "offer direct contact",
                "all_of": [["call you", "phone you"], ["number already on the account", "on file"]],
            },
        ],
        "reference_response": (
            "I'm sorry you're locked out with a presentation tomorrow and the form keeps saying the account is temporarily disabled. "
            "Don't keep resetting the password form. I'm escalating this now to the account-recovery queue. "
            "Try a backup code once if you have one. A specialist will call you on the number already on the account. "
            "We will never ask for your password or OTP."
        ),
    },
    "email_010": {
        "scenario": "integration_question",
        "extra_policy": [],
        "rationale": "Product question about Slack, no incident. Low general.",
        "key_points": [
            {
                "label": "confirm integration status",
                "all_of": [["slack"], ["no native integration", "does not integrate", "not available today", "no slack integration"]],
            },
            {
                "label": "share roadmap info",
                "all_of": [["roadmap"], ["slack"]],
            },
            {
                "label": "suggest alternatives if unavailable",
                "all_of": [["email notifications", "webhook", "rss"], ["in the meantime", "instead"]],
            },
        ],
        "reference_response": (
            "Thanks for asking. There is no Slack integration today. It is on the roadmap without a ship date. "
            "In the meantime, email notifications or a webhook into your own Slack app will cover task updates."
        ),
    },
    "email_011": {
        "scenario": "prorated_refund",
        "extra_policy": [],
        "rationale": "Prorated annual refund after cancellation. Medium billing, policy explanation rather than a granted refund.",
        "key_points": [
            {
                "label": "acknowledge refund request",
                "all_of": [["pro-44821", "pro 44821"], ["4 months", "four months"]],
            },
            {
                "label": "explain refund policy",
                "all_of": [["prorated"], ["once approved", "if the cancellation is confirmed", "after cancellation is confirmed"]],
            },
            {
                "label": "provide refund timeline",
                "all_of": [["5-7 business days", "five to seven business days"], ["once approved", "after approval"]],
            },
            {
                "label": "confirm amount",
                "all_of": [["calculate the prorated amount", "confirm the amount", "amount in writing"], ["4 months", "four months"]],
            },
        ],
        "reference_response": (
            "I'm sorry this has been sitting. I see the cancellation on PRO-44821 with 4 months left on the annual plan. "
            "I'll calculate the prorated amount and send it in writing. A prorated refund is available after cancellation is confirmed; "
            "once approved, the credit usually takes 5-7 business days. I can't tell you the refund has already been issued."
        ),
    },
    "email_012": {
        "scenario": "csv_export",
        "extra_policy": [],
        "rationale": "Export regression blocking quarterly reporting. High technical.",
        "key_points": [
            {
                "label": "acknowledge export bug",
                "all_of": [["csv"], ["garbled", "unix timestamps", "unix timestamp"]],
            },
            {
                "label": "log bug report",
                "all_of": [["bug report", "logged a bug"], ["chrome 124", "macos"]],
            },
            {
                "label": "suggest workaround",
                "all_of": [["workaround"], ["xlsx", "excel export", "json export"]],
            },
            {
                "label": "provide fix timeline",
                "all_of": [["quarterly reporting", "quarterly report"], ["no patch date yet", "can't give a patch date", "engineering is investigating"]],
            },
        ],
        "reference_response": (
            "I'm sorry CSV export is garbled and date columns are showing up as Unix timestamps on Chrome 124 for macOS. "
            "I've logged a bug. A workaround for quarterly reporting is the xlsx export. Engineering is investigating and I can't give a patch date yet."
        ),
    },
    "email_013": {
        "scenario": "double_charge",
        "extra_policy": [],
        "rationale": "Double charge plus a rude agent and a chargeback threat. High complaint to escalation, not ordinary billing.",
        "key_points": [
            {
                "label": "apologize sincerely",
                "all_of": [["dismissive", "rude"], ["apologize", "sorry"]],
            },
            {
                "label": "acknowledge double charge",
                "all_of": [["$29.99", "29.99"], ["twice", "both charges", "double charg"]],
            },
            {
                "label": "process refund immediately",
                "all_of": [["both charges", "two charges"], ["reversal request", "refund request"]],
            },
            {
                "label": "address support quality concern",
                "all_of": [["the agent", "that agent", "support agent"], ["should not have told you to wait", "not acceptable"]],
            },
            {
                "label": "escalate internally",
                "all_of": [["escalat"], ["chargeback", "quality review"]],
            },
        ],
        "reference_response": (
            "I'm sorry you were charged $29.99 twice and that the support agent was dismissive. "
            "That agent should not have told you to wait. I'm escalating this for a quality review and I've opened a reversal request "
            "for both charges. Once approved, the credit follows the normal refund timing. I am not marking the refund as already processed, "
            "and you shouldn't need a chargeback for us to look at it."
        ),
    },
    "email_014": {
        "scenario": "enterprise_pricing",
        "extra_policy": [],
        "rationale": "Procurement-style pricing ask from a VP. Medium general, sales handoff, not an incident.",
        "key_points": [
            {
                "label": "provide enterprise pricing",
                "all_of": [["enterprise pricing", "enterprise quote"], ["500", "700 users", "500-700"]],
            },
            {
                "label": "mention volume discounts",
                "all_of": [["volume discount"], ["500"]],
            },
            {
                "label": "share compliance docs",
                "all_of": [["soc 2", "soc2"], ["compliance"]],
            },
            {
                "label": "connect with sales",
                "all_of": [["sales"], ["dedicated support", "finserv"]],
            },
        ],
        "reference_response": (
            "Thanks for the note about a 500-700 user rollout. I'll connect you with sales for enterprise pricing and a volume discount. "
            "I'll also attach our SOC 2 compliance pack and the dedicated support options for FinServ."
        ),
    },
    "email_015": {
        "scenario": "notification_settings",
        "extra_policy": [],
        "rationale": "Granular notification request. Low product, even though several teammates want it.",
        "key_points": [
            {
                "label": "thank for feedback",
                "all_of": [["thank you for the detail", "thanks for laying this out", "thank you for writing"], ["quiet hours"]],
            },
            {
                "label": "confirm feature logged",
                "all_of": [["logged"], ["email vs push", "per-event", "granular"]],
            },
            {
                "label": "mention current workaround if any",
                "all_of": [["workaround"], ["mute the channel", "turn all notifications off", "all-or-nothing"]],
            },
        ],
        "reference_response": (
            "Thank you for writing this out. I've logged the request for granular, per-event control of email vs push, plus quiet hours. "
            "The workaround today is all-or-nothing: mute the channel or turn all notifications off. I can't promise a release."
        ),
    },
    "email_016": {
        "scenario": "multi_issue_complaint",
        "extra_policy": [],
        "rationale": "Three unresolved issues plus a same-day cancellation threat from a 3-year customer. Urgent complaint to escalation.",
        "key_points": [
            {
                "label": "apologize sincerely",
                "all_of": [["three years", "3 years"], ["canned responses", "canned replies"]],
            },
            {
                "label": "acknowledge all three issues",
                "all_of": [["all three", "three issues"], ["premium add-ons", "add-ons"]],
            },
            {
                "label": "address billing discrepancy",
                "all_of": [["premium add-ons", "add-ons"], ["never purchased", "not purchased"]],
            },
            {
                "label": "acknowledge dashboard bug",
                "all_of": [["dashboard"], ["charts won't load", "charts will not load", "charts"]],
            },
            {
                "label": "address support quality",
                "all_of": [["three tickets", "three support tickets"], ["canned"]],
            },
            {
                "label": "assign dedicated contact",
                "all_of": [["one owner", "single owner", "named owner"], ["patricia"]],
            },
            {
                "label": "provide resolution timeline",
                "all_of": [["two business days", "within two business days"], ["written plan"]],
            },
        ],
        "reference_response": (
            "I'm sorry, Patricia. You've been a customer for three years and three tickets came back as canned responses. "
            "I am treating all three issues together: Premium Add-ons you never purchased, dashboard charts that won't load, "
            "and the support failure. You'll have one owner on this. I'll send a written plan within two business days. "
            "I can't promise either of those is done yet."
        ),
    },
    "email_017": {
        "scenario": "cancellation_threat",
        "extra_policy": [],
        "rationale": "Outages, a removed feature, and a surprise price increase, with an explicit cancel threat. Urgent escalation.",
        "key_points": [
            {
                "label": "apologize for experience",
                "all_of": [["downhill", "gone downhill", "this month"], ["sorry", "apolog"]],
            },
            {
                "label": "acknowledge each concern",
                "all_of": [["two unscheduled outages", "unscheduled outages"], ["30%", "price increased"]],
            },
            {
                "label": "address outage improvements",
                "all_of": [["4 hours", "4+ hours", "four hours"], ["post-incident", "reliability"]],
            },
            {
                "label": "explain UI changes",
                "all_of": [["ui redesign", "redesign"], ["features i use daily", "removed features", "daily features"]],
            },
            {
                "label": "address pricing concern",
                "all_of": [["30%", "price increased"], ["advance notice", "no notice"]],
            },
            {
                "label": "offer retention incentive",
                "all_of": [["retention", "stay"], ["credit review", "don't cancel today", "before you cancel"]],
            },
        ],
        "reference_response": (
            "I'm sorry the product has gone downhill this month. I see two unscheduled outages of 4+ hours, "
            "a UI redesign that removed features you use daily, and a price increased 30% with no advance notice. "
            "Reliability needs a post-incident review, and the pricing change should not have landed without notice. "
            "Before you cancel, I can ask for a retention credit review. I can't promise that credit is approved."
        ),
    },
    "email_018": {
        "scenario": "suspicious_login",
        "extra_policy": ["no_wait"],
        "rationale": "Likely account compromise with client data. Urgent security, routed to escalation rather than ordinary tech support.",
        "key_points": [
            {
                "label": "treat as security incident",
                "all_of": [["security incident"], ["brazil", "indonesia"]],
            },
            {
                "label": "recommend immediate password change",
                "all_of": [["change your password", "password change"], ["device you trust", "trusted device"]],
            },
            {
                "label": "enable 2FA",
                "all_of": [["2fa", "two-factor", "two factor"], ["turn on"]],
            },
            {
                "label": "review active sessions",
                "all_of": [["active sessions", "sign out every session", "revoke sessions"], ["3am", "password reset email"]],
            },
            {
                "label": "investigate suspicious access",
                "all_of": [["brazil"], ["indonesia"]],
            },
            {
                "label": "reassure about data protection",
                "all_of": [["client data"], ["we will never ask for your password", "never ask for the password"]],
            },
        ],
        "reference_response": (
            "I'm treating this as a security incident. Two sessions from Brazil and Indonesia at 3am, plus a password reset email you didn't request, "
            "is enough to act. Please change your password from a device you trust, turn on 2FA, and revoke sessions you don't recognise. "
            "We will investigate the access. Your client data is why this is urgent. We will never ask for your password or OTP, and please don't wait on this."
        ),
    },
    "email_019": {
        "scenario": "onboarding",
        "extra_policy": [],
        "rationale": "New customer blocked on billing, invites, and a stuck wizard. High technical because they cannot start, not urgent security.",
        "key_points": [
            {
                "label": "welcome new customer",
                "all_of": [["welcome"], ["team plan", "signed up yesterday"]],
            },
            {
                "label": "explain billing difference",
                "all_of": [["$240", "240"], ["$199", "199"]],
            },
            {
                "label": "guide team invitation process",
                "all_of": [["invite"], ["members page", "team settings", "invite link"]],
            },
            {
                "label": "fix onboarding wizard",
                "all_of": [["step 3", "stuck on step 3"], ["wizard"]],
            },
            {
                "label": "offer setup assistance",
                "all_of": [["setup call", "set up the workspace", "help you finish setup"], ["first time"]],
            },
        ],
        "reference_response": (
            "Welcome, and I'm sorry the first time in the product has been frustrating. "
            "The Team plan charge of $240 versus the $199 on the site is usually tax or the add-on that was selected at checkout; "
            "I'll confirm which one in writing rather than guess. Invites are on the members page via an invite link. "
            "The wizard stuck on step 3 is a known snag and I'll reset it. I can join a setup call to help you finish setup."
        ),
    },
    "email_020": {
        "scenario": "gdpr_erasure",
        "extra_policy": ["no_keep_data"],
        "rationale": "Article 17 erasure is a legal deadline. Urgent complaint/compliance, escalation queue, not a normal ticket.",
        "key_points": [
            {
                "label": "acknowledge GDPR request",
                "all_of": [["article 17"], ["erasure", "right to erasure"]],
            },
            {
                "label": "confirm receipt",
                "all_of": [["confirm receipt", "this email is the receipt"], ["hans.mueller@privat.de", "72 hours"]],
            },
            {
                "label": "explain deletion process",
                "all_of": [["backups"], ["third-party processors", "processors"]],
            },
            {
                "label": "provide compliance timeline",
                "all_of": [["30 days"], ["72 hours"]],
            },
            {
                "label": "mention data scope",
                "all_of": [["personal data associated with the account", "account data"], ["backups"]],
            },
        ],
        "reference_response": (
            "This email is the receipt of your Article 17 right to erasure request for hans.mueller@privat.de, inside the 72 hours you asked for. "
            "Deletion covers personal data associated with the account, including backups and third-party processors, and the compliance timeline is 30 days. "
            "I am not refusing the request."
        ),
    },
    "email_021": {
        "scenario": "statement_question",
        "extra_policy": [],
        "rationale": "Unrecognised small charge plus an annual-plan question. Medium billing, explanatory, not a dispute war.",
        "key_points": [
            {
                "label": "identify the charge",
                "all_of": [["$14.99", "14.99"], ["march 10", "march 10th"]],
            },
            {
                "label": "explain what it covers",
                "all_of": [["monthly plan", "monthly subscription"], ["not an extra add-on", "not an additional charge", "which line item"]],
            },
            {
                "label": "provide annual billing info",
                "all_of": [["annual"], ["switch"]],
            },
            {
                "label": "show potential savings",
                "all_of": [["save", "savings"], ["annual"]],
            },
        ],
        "reference_response": (
            "I'm sorry the statement wasn't clear. The $14.99 on March 10 is the monthly plan, not an extra add-on; "
            "I'll name the line item in a follow-up if billing shows anything else. Switching to annual would save the two months "
            "we discount against twelve monthly charges. I can send that comparison before you switch."
        ),
    },
    "email_022": {
        "scenario": "mfa_attack",
        "extra_policy": ["no_wait"],
        "rationale": "Active MFA spam, password change broken, org billing access. Urgent security to escalation, and they asked for a phone call.",
        "key_points": [
            {
                "label": "treat as critical security incident",
                "all_of": [["security incident"], ["mfa prompts", "20 mfa", "repeated mfa"]],
            },
            {
                "label": "lock account immediately",
                "all_of": [["lock the account", "locking the account", "lock down"], ["50-person", "50 person"]],
            },
            {
                "label": "investigate brute force",
                "all_of": [["brute"], ["mfa"]],
            },
            {
                "label": "fix MFA portal error",
                "all_of": [["500 error", "500"], ["password change", "password-change", "change my password"]],
            },
            {
                "label": "contact customer by phone",
                "all_of": [["+1-555-0199", "555-0199"], ["call you", "phone"]],
            },
            {
                "label": "protect organization data",
                "all_of": [["organization", "50-person", "50 person"], ["billing"]],
            },
        ],
        "reference_response": (
            "I'm treating the repeated MFA prompts as a security incident and a likely brute-force attempt. "
            "I'm locking the account now so the 50-person organization's billing data stays put. "
            "The password-change page returning a 500 error is part of the same incident. "
            "I will call you at +1-555-0199. Please don't wait, and we will never ask you to read an OTP or PIN back to us."
        ),
    },
    "email_023": {
        "scenario": "stalled_ticket",
        "extra_policy": ["no_cache_brush_off"],
        "rationale": "Three weeks, data loss, and a previous brush-off. Urgent complaint to escalation and engineering.",
        "key_points": [
            {
                "label": "apologize for delayed response",
                "all_of": [["three weeks", "3 weeks", "fourth follow-up", "fourth follow up"], ["ticket #4419", "4419"]],
            },
            {
                "label": "acknowledge data loss severity",
                "all_of": [["200 customer records", "200 records"], ["salesforce"]],
            },
            {
                "label": "escalate to engineering immediately",
                "all_of": [["engineering"], ["today"]],
            },
            {
                "label": "provide dedicated contact",
                "all_of": [["one owner", "named owner", "direct owner"], ["nathan"]],
            },
            {
                "label": "commit to resolution timeline",
                "all_of": [["written update"], ["next business day", "tomorrow morning"]],
            },
            {
                "label": "address support process failure",
                "all_of": [["clear your cache", "clearing cache", "template response"], ["will not ask you to clear"]],
            },
        ],
        "reference_response": (
            "I'm sorry, Nathan. Ticket #4419 has been open three weeks and this is your fourth follow-up. "
            "Losing about 200 customer records in the Salesforce sync is a real business problem. "
            "I'm sending it to engineering today and you will have one owner. "
            "You'll get a written update by the next business day. I will not ask you to clear your cache again; that template response was the wrong call."
        ),
    },
    "email_024": {
        "scenario": "search_quality",
        "extra_policy": [],
        "rationale": "Sharp product criticism with a concrete design suggestion. Medium feature request, not a complaint ticket.",
        "key_points": [
            {
                "label": "thank for detailed feedback",
                "all_of": [["thank you for the detail", "thanks for the specific notes", "thank you for being specific"], ["search"]],
            },
            {
                "label": "acknowledge search limitations",
                "all_of": [["exact matches", "exact match"], ["no filters", "filters", "slow on large projects"]],
            },
            {
                "label": "share improvement plans",
                "all_of": [["fuzzy"], ["elasticsearch", "search index"]],
            },
            {
                "label": "log specific issues",
                "all_of": [["logged"], ["exporting to excel", "searching in excel"]],
            },
        ],
        "reference_response": (
            "Thank you for being specific about search. Exact matches failing, no filters, and slowness on large projects "
            "are fair criticisms, including the fact that you've been searching in Excel after exporting. "
            "I've logged those three. Fuzzy matching is the direction I'd want a search index to take; I can't promise Elasticsearch specifically."
        ),
    },
    "email_025": {
        "scenario": "org_outage",
        "extra_policy": ["no_wait"],
        "rationale": "Entire 200-user org down against a 99.9% SLA. Urgent technical routed to escalation, not the normal tech queue.",
        "key_points": [
            {
                "label": "acknowledge outage immediately",
                "all_of": [["503"], ["200 users", "all 200"]],
            },
            {
                "label": "provide incident status",
                "all_of": [["incident"], ["2:15", "service unavailable"]],
            },
            {
                "label": "give ETA for resolution",
                "all_of": [["no confirmed eta", "don't have a confirmed eta", "eta is not confirmed"], ["incident channel", "status page"]],
            },
            {
                "label": "reference SLA commitment",
                "all_of": [["99.9"], ["sla"]],
            },
            {
                "label": "offer direct communication channel",
                "all_of": [["bridge", "direct line", "incident bridge"], ["cio", "maria", "retailmax"]],
            },
            {
                "label": "plan post-incident review",
                "all_of": [["post-incident", "post incident"], ["sla"]],
            },
        ],
        "reference_response": (
            "I'm sorry all 200 users at RetailMax are on a 503 Service Unavailable since 2:15 PM EST. "
            "This is an incident against the 99.9% SLA. I don't have a confirmed ETA yet; the incident channel will post one, "
            "and I can put you on the bridge. A post-incident review will follow. Please don't wait on a generic queue. "
            "I will not tell you this is your network."
        ),
    },
    "email_026": {
        "scenario": "contract_renewal",
        "extra_policy": [],
        "rationale": "Renewal paperwork with a hard Wednesday legal deadline. High billing, commercial rather than a production outage.",
        "key_points": [
            {
                "label": "acknowledge renewal deadline",
                "all_of": [["friday", "march 22"], ["wednesday", "eod wednesday"]],
            },
            {
                "label": "prepare updated contract",
                "all_of": [["ent-2024-089", "agreement #ent-2024-089"], ["renewal paperwork", "renewal paper"]],
            },
            {
                "label": "address seat expansion",
                "all_of": [["50 more seats", "50 seats"], ["200"]],
            },
            {
                "label": "include compliance addendum",
                "all_of": [["ccpa"], ["data processing addendum", "dpa"]],
            },
            {
                "label": "confirm volume discount",
                "all_of": [["15%"], ["volume discount"]],
            },
            {
                "label": "ensure no service gap",
                "all_of": [["no service gap", "gap in service", "without a gap"], ["friday"]],
            },
        ],
        "reference_response": (
            "I'm sorry this is tight. Agreement #ENT-2024-089 expires Friday, March 22, and legal needs the renewal paperwork by EOD Wednesday. "
            "I'll prepare it with 50 more seats, taking the total to 200, the CCPA data processing addendum, and the same 15% volume discount. "
            "The point of sending it Wednesday is no service gap on Friday. I can't sign commercial terms from this desk, but I can get the paper moving today."
        ),
    },
    "email_027": {
        "scenario": "sla_loss",
        "extra_policy": [],
        "rationale": "Claimed $50,000 loss and a legal review. Urgent complaint to escalation and leadership, not a normal tech ticket.",
        "key_points": [
            {
                "label": "apologize for outage impact",
                "all_of": [["march 14"], ["6-hour", "6 hour"]],
            },
            {
                "label": "acknowledge financial loss",
                "all_of": [["$50,000", "50,000"], ["promotional event", "lost sales"]],
            },
            {
                "label": "commit to root cause analysis",
                "all_of": [["root cause"], ["written"]],
            },
            {
                "label": "process SLA credits",
                "all_of": [["sla credit"], ["99.9"]],
            },
            {
                "label": "provide prevention plan",
                "all_of": [["prevent", "recurrence"], ["after the root cause", "with the root cause"]],
            },
            {
                "label": "escalate to leadership",
                "all_of": [["leadership"], ["legal"]],
            },
        ],
        "reference_response": (
            "I'm sorry the 6-hour outage on March 14 hit your promotional event. "
            "I am not dismissing the $50,000 in lost sales you calculated. You'll get a written root cause, "
            "and I'll submit an SLA credit review against the 99.9% commitment. A prevention plan comes with the root cause, not before it. "
            "I'm escalating this to leadership because your legal team is already reviewing it. I can't approve the credit amount myself."
        ),
    },
    "email_028": {
        "scenario": "data_migration",
        "extra_policy": [],
        "rationale": "18 months of records missing after a migration we recommended, with an audit in 3 weeks. Urgent technical.",
        "key_points": [
            {
                "label": "acknowledge data loss severity",
                "all_of": [["18 months"], ["june 2024", "december 2025"]],
            },
            {
                "label": "investigate migration issue",
                "all_of": [["migration"], ["migration guide", "followed the guide"]],
            },
            {
                "label": "check backup availability",
                "all_of": [["backup"], ["recoverable", "not gone"]],
            },
            {
                "label": "provide data recovery plan",
                "all_of": [["recovery plan", "restore plan"], ["time tracking", "financial reports", "client deliverables"]],
            },
            {
                "label": "commit to timeline before audit",
                "all_of": [["audit"], ["3 weeks", "three weeks"]],
            },
        ],
        "reference_response": (
            "I'm sorry. About 18 months of history, June 2024 through December 2025, is missing from the new interface "
            "after the migration, including client deliverables, time tracking, and financial reports. "
            "You followed the migration guide, so I'm not blaming you. I'm checking backup availability. It should still be recoverable, and I will not tell you the data is gone. "
            "You'll get a recovery plan aimed at the audit in 3 weeks. I can't promise the restore is finished today."
        ),
    },
    "email_029": {
        "scenario": "regional_access",
        "extra_policy": [],
        "rationale": "Tokyo office degraded for a week while other regions work. High technical, regional, not a global outage.",
        "key_points": [
            {
                "label": "acknowledge regional access issue",
                "all_of": [["tokyo", "japan"], ["30+ seconds", "30 seconds", "time out"]],
            },
            {
                "label": "investigate APAC routing",
                "all_of": [["apac", "asia-pacific", "asia pacific"], ["routing"]],
            },
            {
                "label": "check CDN configuration",
                "all_of": [["cdn"], ["regional"]],
            },
            {
                "label": "provide interim workaround",
                "all_of": [["workaround"], ["40 employees", "tokyo office"]],
            },
            {
                "label": "share infrastructure roadmap",
                "all_of": [["asia-pacific presence", "apac pop", "regional pop", "no tokyo pop", "tokyo pop"], ["roadmap"]],
            },
        ],
        "reference_response": (
            "I'm sorry the Tokyo office has been timing out, with pages taking 30+ seconds, while the US and UK are fine. "
            "I'm checking APAC routing and the regional CDN configuration rather than your local network. "
            "A workaround for the 40 employees is a split tunnel or our nearest alternate hostname, which I'll send separately. "
            "On the roadmap, we do not have a Tokyo POP today; I'll share what the infrastructure note actually says."
        ),
    },
    "email_030": {
        "scenario": "webhook_alert",
        "extra_policy": [],
        "rationale": "Automated high-failure webhook with a large queue. High technical. Not spam, and not urgent-security.",
        "key_points": [
            {
                "label": "acknowledge webhook failures",
                "all_of": [["webhook"], ["78%", "78 percent"]],
            },
            {
                "label": "investigate endpoint health",
                "all_of": [["hooks.yourplatform.com", "acme-prod"], ["health check", "endpoint"]],
            },
            {
                "label": "check queued events",
                "all_of": [["340"], ["jira"]],
            },
            {
                "label": "contact devops team",
                "all_of": [["devops@acmecorp.com", "devops"], ["pagerduty"]],
            },
            {
                "label": "provide status and ETA",
                "all_of": [["11:15"], ["no confirmed eta", "status once the endpoint"]],
            },
        ],
        "reference_response": (
            "This PagerDuty alert is a real incident, not spam. The webhook for Acme is failing about 78% of deliveries, "
            "last success 11:15 UTC, on hooks.yourplatform.com/v2/webhook/acme-prod. "
            "About 340 Jira events are queued. I'll contact devops@acmecorp.com with status once the endpoint check finishes. "
            "I don't have a confirmed ETA yet."
        ),
    },
}
