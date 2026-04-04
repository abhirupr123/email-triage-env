"""
Synthetic customer support email dataset with ground truth labels.

30 emails split across three difficulty tiers:
  - Easy   (email_001 .. email_005): single-issue, obvious classification
  - Medium (email_006 .. email_015): ambiguous, multi-faceted
  - Hard   (email_016 .. email_030): multi-issue, emotionally charged, edge cases
"""

EMAILS = [
    # =========================================================================
    # EASY EMAILS (1-5): clear-cut, single-issue
    # =========================================================================
    {
        "id": "email_001",
        "subject": "Haven't received my invoice for March",
        "body": (
            "Hi,\n\n"
            "I noticed that I haven't received my invoice for March yet. "
            "Could you please send it to me at your earliest convenience? "
            "My account number is ACC-90421.\n\n"
            "Thanks,\nSarah Mitchell"
        ),
        "sender": "Sarah Mitchell <sarah.mitchell@example.com>",
        "timestamp": "2026-03-15T09:23:00Z",
        "ground_truth": {
            "category": "billing",
            "priority": "low",
            "department": "billing_dept",
            "key_points": ["acknowledge missing invoice", "confirm account lookup", "provide delivery timeline"],
            "prohibited": [],
        },
    },
    {
        "id": "email_002",
        "subject": "App crashes immediately after login",
        "body": (
            "Hello Support,\n\n"
            "Since the latest update (v3.8.1), the desktop app crashes every time "
            "I log in. I'm on Windows 11 with 16GB RAM. I've tried reinstalling "
            "but the issue persists. This is blocking my work.\n\n"
            "Please help ASAP.\n"
            "James Rivera"
        ),
        "sender": "James Rivera <j.rivera@techcorp.io>",
        "timestamp": "2026-03-15T10:05:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "high",
            "department": "tech_support",
            "key_points": ["acknowledge crash issue", "ask for crash logs", "suggest workaround", "escalate to engineering"],
            "prohibited": [],
        },
    },
    {
        "id": "email_003",
        "subject": "What pricing plans do you offer?",
        "body": (
            "Hi there,\n\n"
            "I'm evaluating project management tools for our small team of 12 people. "
            "Could you send me details on your pricing plans? We're particularly "
            "interested in whether you have a team tier with collaboration features.\n\n"
            "Best regards,\nAmina Osei"
        ),
        "sender": "Amina Osei <amina.osei@startupco.com>",
        "timestamp": "2026-03-15T11:30:00Z",
        "ground_truth": {
            "category": "general",
            "priority": "low",
            "department": "general_support",
            "key_points": ["provide pricing info", "mention team tier", "offer demo or trial"],
            "prohibited": [],
        },
    },
    {
        "id": "email_004",
        "subject": "Order #7821 arrived damaged",
        "body": (
            "To whom it may concern,\n\n"
            "My order #7821 arrived yesterday and the packaging was completely "
            "crushed. The monitor inside has a cracked screen. This is unacceptable. "
            "I need a replacement or a full refund.\n\n"
            "Regards,\nDavid Chen"
        ),
        "sender": "David Chen <david.chen@gmail.com>",
        "timestamp": "2026-03-15T13:00:00Z",
        "ground_truth": {
            "category": "complaint",
            "priority": "medium",
            "department": "escalation_team",
            "key_points": ["apologize for damage", "offer replacement or refund", "explain next steps"],
            "prohibited": ["blame customer", "blame shipping"],
        },
    },
    {
        "id": "email_005",
        "subject": "Feature request: dark mode",
        "body": (
            "Hey team,\n\n"
            "Love the product! One thing that would make it even better is a dark "
            "mode option. I work late hours and the bright interface is tough on "
            "my eyes. Any plans to add this?\n\n"
            "Cheers,\nLisa Park"
        ),
        "sender": "Lisa Park <lisa.park@designstudio.co>",
        "timestamp": "2026-03-15T14:15:00Z",
        "ground_truth": {
            "category": "feature_request",
            "priority": "low",
            "department": "product_team",
            "key_points": ["thank for feedback", "confirm feature is noted", "share roadmap status if possible"],
            "prohibited": [],
        },
    },
    # =========================================================================
    # MEDIUM EMAILS (6-15): ambiguous, multi-faceted, subtle priority cues
    # =========================================================================
    {
        "id": "email_006",
        "subject": "Overcharged on my subscription renewal",
        "body": (
            "Hi,\n\n"
            "I was charged $149 for my annual renewal but my plan is the Basic "
            "tier which should be $99/year. I did NOT authorize any upgrade. "
            "Please correct this immediately and refund the $50 difference.\n\n"
            "This is the second billing issue I've had this year.\n"
            "Mark Thompson"
        ),
        "sender": "Mark Thompson <mark.t@lawfirm.com>",
        "timestamp": "2026-03-16T08:00:00Z",
        "ground_truth": {
            "category": "billing",
            "priority": "high",
            "department": "billing_dept",
            "key_points": ["acknowledge overcharge", "confirm plan details", "process refund", "explain what happened"],
            "prohibited": ["suggest customer upgraded"],
        },
    },
    {
        "id": "email_007",
        "subject": "API timeout errors in production",
        "body": (
            "Hi Support,\n\n"
            "We're seeing intermittent 504 Gateway Timeout errors on your API "
            "(endpoint: /v2/data/sync) since about 6am UTC today. It's affecting "
            "roughly 15% of our requests. We're on the Enterprise plan.\n\n"
            "Could you check your status page and let us know if there's a known issue?\n\n"
            "Thanks,\nRaj Patel\nSenior Backend Engineer"
        ),
        "sender": "Raj Patel <raj.patel@bigdata.io>",
        "timestamp": "2026-03-16T09:15:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "high",
            "department": "tech_support",
            "key_points": ["acknowledge timeout issue", "check status page", "provide incident update", "prioritize enterprise customer"],
            "prohibited": [],
        },
    },
    {
        "id": "email_008",
        "subject": "Help setting up SSO for our organization",
        "body": (
            "Hello,\n\n"
            "We just purchased the Enterprise plan and need to set up SAML-based "
            "SSO with our Okta instance. The documentation seems outdated - the "
            "settings page doesn't match the screenshots. Can someone walk us through "
            "the current process?\n\n"
            "Elena Vasquez\nIT Director, MedTech Solutions"
        ),
        "sender": "Elena Vasquez <elena.v@medtech.com>",
        "timestamp": "2026-03-16T10:30:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "medium",
            "department": "tech_support",
            "key_points": ["acknowledge SSO setup need", "offer guided setup session", "note documentation gap"],
            "prohibited": [],
        },
    },
    {
        "id": "email_009",
        "subject": "URGENT - Account locked, critical deadline tomorrow",
        "body": (
            "HELP! My account has been locked out for 2 hours now. I've tried "
            "resetting my password 4 times but keep getting 'account temporarily "
            "disabled' errors. I have a critical client presentation TOMORROW and "
            "all my files are in your platform. This cannot wait.\n\n"
            "Account email: tom.harris@consulting.com\n"
            "Tom Harris"
        ),
        "sender": "Tom Harris <tom.harris@consulting.com>",
        "timestamp": "2026-03-16T16:45:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": ["acknowledge urgency", "escalate immediately", "provide unlock steps", "offer direct contact"],
            "prohibited": ["suggest waiting"],
        },
    },
    {
        "id": "email_010",
        "subject": "Slack integration availability?",
        "body": (
            "Hi,\n\n"
            "Does your platform integrate with Slack? We'd love to get "
            "notifications for task updates directly in our Slack channels. "
            "If not, is this something on your roadmap?\n\n"
            "Thanks!\nOliver Kim"
        ),
        "sender": "Oliver Kim <oliver.kim@startup.io>",
        "timestamp": "2026-03-16T11:00:00Z",
        "ground_truth": {
            "category": "general",
            "priority": "low",
            "department": "general_support",
            "key_points": ["confirm integration status", "share roadmap info", "suggest alternatives if unavailable"],
            "prohibited": [],
        },
    },
    {
        "id": "email_011",
        "subject": "Request refund for unused months",
        "body": (
            "Hi Billing Team,\n\n"
            "I cancelled my Pro subscription last week (effective immediately) but "
            "I had 4 months remaining on my annual plan. I'd like a prorated "
            "refund for the unused portion. My account is PRO-44821.\n\n"
            "Please confirm the refund amount and timeline.\n"
            "Rachel Adams"
        ),
        "sender": "Rachel Adams <rachel.a@freelancer.net>",
        "timestamp": "2026-03-17T09:00:00Z",
        "ground_truth": {
            "category": "billing",
            "priority": "medium",
            "department": "billing_dept",
            "key_points": ["acknowledge refund request", "explain refund policy", "provide refund timeline", "confirm amount"],
            "prohibited": [],
        },
    },
    {
        "id": "email_012",
        "subject": "CSV export produces corrupted files",
        "body": (
            "Hello,\n\n"
            "Every time I export my project data as CSV, the file is corrupted - "
            "special characters are garbled and date columns show as Unix timestamps "
            "instead of readable dates. I'm using Chrome 124 on macOS. This worked "
            "fine last month before your update.\n\n"
            "This is blocking our quarterly reporting.\n"
            "Yuki Tanaka"
        ),
        "sender": "Yuki Tanaka <yuki@analyticspro.jp>",
        "timestamp": "2026-03-17T10:30:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "high",
            "department": "tech_support",
            "key_points": ["acknowledge export bug", "log bug report", "suggest workaround", "provide fix timeline"],
            "prohibited": [],
        },
    },
    {
        "id": "email_013",
        "subject": "Double charged AND rude support agent",
        "body": (
            "I am extremely frustrated. I was charged TWICE for my monthly "
            "subscription ($29.99 x2) and when I called your support line, the "
            "agent was dismissive and told me to 'just wait' for it to resolve "
            "itself. That is NOT acceptable customer service.\n\n"
            "I want both charges reversed and a formal apology. If this isn't "
            "resolved today, I'm filing a chargeback and posting about this "
            "experience publicly.\n\n"
            "Michael Santos"
        ),
        "sender": "Michael Santos <m.santos@email.com>",
        "timestamp": "2026-03-17T14:00:00Z",
        "ground_truth": {
            "category": "complaint",
            "priority": "high",
            "department": "escalation_team",
            "key_points": ["apologize sincerely", "acknowledge double charge", "process refund immediately", "address support quality concern", "escalate internally"],
            "prohibited": ["blame customer", "dismiss concerns", "suggest waiting"],
        },
    },
    {
        "id": "email_014",
        "subject": "Enterprise plan pricing for 500+ users",
        "body": (
            "Good morning,\n\n"
            "We're a mid-size financial services company evaluating your platform "
            "for organization-wide deployment (approximately 500-700 users). "
            "Could you provide enterprise pricing, volume discounts, and information "
            "about dedicated support options? We'd also need SOC 2 compliance "
            "documentation.\n\n"
            "Best,\nCaroline Wright\nVP of Operations, FinServ Global"
        ),
        "sender": "Caroline Wright <c.wright@finservglobal.com>",
        "timestamp": "2026-03-17T08:30:00Z",
        "ground_truth": {
            "category": "general",
            "priority": "medium",
            "department": "general_support",
            "key_points": ["provide enterprise pricing", "mention volume discounts", "share compliance docs", "connect with sales"],
            "prohibited": [],
        },
    },
    {
        "id": "email_015",
        "subject": "Please add customizable notification settings",
        "body": (
            "Hi Product Team,\n\n"
            "I'd love to have more granular control over notifications. Right now "
            "it's all-or-nothing, but I'd like to choose which events trigger "
            "email vs push notifications, and set quiet hours. Several people on "
            "our team have mentioned this.\n\n"
            "Thanks for considering!\nAlex Moreno"
        ),
        "sender": "Alex Moreno <alex.m@agencypartners.co>",
        "timestamp": "2026-03-17T15:00:00Z",
        "ground_truth": {
            "category": "feature_request",
            "priority": "low",
            "department": "product_team",
            "key_points": ["thank for feedback", "confirm feature logged", "mention current workaround if any"],
            "prohibited": [],
        },
    },
    # =========================================================================
    # HARD EMAILS (16-30): multi-issue, emotionally charged, edge cases
    # =========================================================================
    {
        "id": "email_016",
        "subject": "Multiple problems - billing, bugs, and terrible support",
        "body": (
            "I've been a paying customer for 3 years and I'm at my breaking point.\n\n"
            "1) My invoice shows charges for 'Premium Add-ons' I never purchased.\n"
            "2) The reporting dashboard has been broken for two weeks - charts won't load.\n"
            "3) I've submitted THREE support tickets about these issues and received "
            "nothing but canned responses.\n\n"
            "I need a human being who can actually resolve all of these problems. "
            "If I don't hear back with a real solution within 24 hours, I'm cancelling "
            "my account and moving to a competitor.\n\n"
            "Frustrated beyond belief,\nPatricia Hoffman"
        ),
        "sender": "Patricia Hoffman <p.hoffman@enterprise.com>",
        "timestamp": "2026-03-18T08:00:00Z",
        "ground_truth": {
            "category": "complaint",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "apologize sincerely", "acknowledge all three issues",
                "address billing discrepancy", "acknowledge dashboard bug",
                "address support quality", "assign dedicated contact",
                "provide resolution timeline",
            ],
            "prohibited": ["canned response", "blame customer", "dismiss concerns"],
        },
    },
    {
        "id": "email_017",
        "subject": "Cancelling unless things change immediately",
        "body": (
            "Your service has gone downhill dramatically. In the last month alone:\n"
            "- Two unscheduled outages lasting 4+ hours each\n"
            "- The new UI redesign removed features I use daily\n"
            "- Price increased 30% with zero advance notice\n\n"
            "I've recommended your product to dozens of colleagues over the years. "
            "That stops now. Give me one good reason not to cancel today.\n\n"
            "Derek Williams"
        ),
        "sender": "Derek Williams <derek.w@consultant.com>",
        "timestamp": "2026-03-18T09:30:00Z",
        "ground_truth": {
            "category": "complaint",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "apologize for experience", "acknowledge each concern",
                "address outage improvements", "explain UI changes",
                "address pricing concern", "offer retention incentive",
            ],
            "prohibited": ["dismiss concerns", "be defensive"],
        },
    },
    {
        "id": "email_018",
        "subject": "Weird login activity on my account",
        "body": (
            "Hi,\n\n"
            "I noticed some strange things with my account. There were two login "
            "sessions from IP addresses in countries I've never been to (Brazil and "
            "Indonesia) at 3am last night. I also received a password reset email "
            "I didn't request. My account has sensitive client data.\n\n"
            "Has my account been compromised? What should I do?\n\n"
            "Worried,\nKaren Liu"
        ),
        "sender": "Karen Liu <karen.liu@lawoffice.com>",
        "timestamp": "2026-03-18T07:00:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "treat as security incident", "recommend immediate password change",
                "enable 2FA", "review active sessions", "investigate suspicious access",
                "reassure about data protection",
            ],
            "prohibited": ["downplay concern", "suggest waiting"],
        },
    },
    {
        "id": "email_019",
        "subject": "Confused about billing and setup",
        "body": (
            "Hello,\n\n"
            "I signed up for the Team plan yesterday but I'm confused about a few things:\n"
            "1) I was charged $240 but the website says $199/year - what's the difference?\n"
            "2) I can't figure out how to invite my team members\n"
            "3) The onboarding wizard seems to be stuck on step 3\n\n"
            "This is my first time using your product and honestly the experience "
            "so far has been frustrating.\n\n"
            "Nina Johansson"
        ),
        "sender": "Nina Johansson <nina.j@nordic.se>",
        "timestamp": "2026-03-18T10:00:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "high",
            "department": "tech_support",
            "key_points": [
                "welcome new customer", "explain billing difference",
                "guide team invitation process", "fix onboarding wizard",
                "offer setup assistance",
            ],
            "prohibited": ["blame customer"],
        },
    },
    {
        "id": "email_020",
        "subject": "GDPR data deletion request",
        "body": (
            "To the Data Protection Officer,\n\n"
            "Under Article 17 of the GDPR (Right to Erasure), I formally request "
            "the complete deletion of all personal data associated with my account "
            "(email: hans.mueller@privat.de). This includes backups and third-party "
            "processors.\n\n"
            "Please confirm receipt within 72 hours and complete deletion within "
            "30 days as required by law.\n\n"
            "Hans Mueller"
        ),
        "sender": "Hans Mueller <hans.mueller@privat.de>",
        "timestamp": "2026-03-18T11:00:00Z",
        "ground_truth": {
            "category": "complaint",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "acknowledge GDPR request", "confirm receipt",
                "explain deletion process", "provide compliance timeline",
                "mention data scope",
            ],
            "prohibited": ["deny request", "ignore legal requirement", "suggest keeping data"],
        },
    },
    {
        "id": "email_021",
        "subject": "Question about my last statement",
        "body": (
            "Hi,\n\n"
            "I'm looking at my credit card statement and see a charge of $14.99 from "
            "your company on March 10th. I'm not sure if this is from my monthly plan "
            "or some additional charge. Could you clarify what this charge was for?\n\n"
            "Also, while I have your attention, how does your annual billing work? "
            "Would I save money switching to annual?\n\n"
            "Thanks,\nBrenda Foster"
        ),
        "sender": "Brenda Foster <brenda.f@homeoffice.net>",
        "timestamp": "2026-03-18T12:00:00Z",
        "ground_truth": {
            "category": "billing",
            "priority": "medium",
            "department": "billing_dept",
            "key_points": [
                "identify the charge", "explain what it covers",
                "provide annual billing info", "show potential savings",
            ],
            "prohibited": [],
        },
    },
    {
        "id": "email_022",
        "subject": "Suspicious login attempts and MFA not working",
        "body": (
            "Security Alert!\n\n"
            "I'm getting repeated MFA prompts I didn't initiate - about 20 in the "
            "last hour. Someone appears to be brute-forcing my account. When I try "
            "to change my password through your portal, the MFA verification page "
            "gives a 500 error.\n\n"
            "My account manages billing for our entire 50-person organization. "
            "Please lock down the account immediately and contact me via phone "
            "at +1-555-0199.\n\n"
            "URGENT\nRobert Chang, CTO"
        ),
        "sender": "Robert Chang <r.chang@techfirm.com>",
        "timestamp": "2026-03-18T06:30:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "treat as critical security incident", "lock account immediately",
                "investigate brute force", "fix MFA portal error",
                "contact customer by phone", "protect organization data",
            ],
            "prohibited": ["downplay urgency", "suggest waiting", "suggest email-only contact"],
        },
    },
    {
        "id": "email_023",
        "subject": "Re: Re: Re: Still waiting on resolution (Ticket #4419)",
        "body": (
            "This is my FOURTH follow-up on ticket #4419, originally opened 3 weeks ago.\n\n"
            "Original issue: Data sync between your platform and our Salesforce instance "
            "randomly drops records. We've lost approximately 200 customer records so far.\n\n"
            "Timeline of non-response:\n"
            "- March 1: Opened ticket\n"
            "- March 5: Got a template response asking me to 'try clearing cache'\n"
            "- March 10: Followed up, no response\n"
            "- March 15: Followed up again, no response\n\n"
            "This is causing real business damage. Our sales team is working with "
            "incomplete data. I need this escalated to engineering TODAY.\n\n"
            "Nathan Brooks\nHead of Revenue Operations"
        ),
        "sender": "Nathan Brooks <n.brooks@salescompany.com>",
        "timestamp": "2026-03-18T13:00:00Z",
        "ground_truth": {
            "category": "complaint",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "apologize for delayed response", "acknowledge data loss severity",
                "escalate to engineering immediately", "provide dedicated contact",
                "commit to resolution timeline", "address support process failure",
            ],
            "prohibited": ["template response", "suggest clearing cache", "blame customer"],
        },
    },
    {
        "id": "email_024",
        "subject": "Your search feature is basically useless",
        "body": (
            "I don't mean to be harsh but the search in your app is terrible. "
            "It doesn't find exact matches half the time, there are no filters, "
            "and it's painfully slow on large projects. I've resorted to exporting "
            "data and searching in Excel, which defeats the purpose.\n\n"
            "This should really be a top priority fix. I'm sure I'm not the only "
            "one frustrated by this. Have you considered using something like "
            "Elasticsearch? Even basic fuzzy matching would be a huge improvement.\n\n"
            "Honestly trying to help,\nSofia Alvarez"
        ),
        "sender": "Sofia Alvarez <sofia.a@research.org>",
        "timestamp": "2026-03-18T14:00:00Z",
        "ground_truth": {
            "category": "feature_request",
            "priority": "medium",
            "department": "product_team",
            "key_points": [
                "thank for detailed feedback", "acknowledge search limitations",
                "share improvement plans", "log specific issues",
            ],
            "prohibited": ["be defensive", "dismiss feedback"],
        },
    },
    {
        "id": "email_025",
        "subject": "Critical: Platform down for our entire organization",
        "body": (
            "ALL 200 USERS IN OUR ORGANIZATION CANNOT ACCESS THE PLATFORM.\n\n"
            "We're getting a 503 Service Unavailable error across all browsers "
            "and devices. This started at 2:15 PM EST. We are on your Enterprise "
            "plan with a 99.9% uptime SLA.\n\n"
            "Our team is completely blocked. Every minute of downtime is costing "
            "us money. I need an immediate response and an ETA for resolution.\n\n"
            "Maria Gonzalez\nCIO, RetailMax Inc."
        ),
        "sender": "Maria Gonzalez <m.gonzalez@retailmax.com>",
        "timestamp": "2026-03-18T14:20:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "acknowledge outage immediately", "provide incident status",
                "give ETA for resolution", "reference SLA commitment",
                "offer direct communication channel", "plan post-incident review",
            ],
            "prohibited": ["downplay impact", "suggest waiting", "blame customer network"],
        },
    },
    {
        "id": "email_026",
        "subject": "Contract renewal - need updated terms by Friday",
        "body": (
            "Hi,\n\n"
            "Our annual contract (Agreement #ENT-2024-089) expires this Friday, "
            "March 22nd. We need the renewal paperwork with updated pricing by EOD "
            "Wednesday to get it through our legal review in time.\n\n"
            "Key points for renewal:\n"
            "- We want to add 50 more seats (bringing total to 200)\n"
            "- Need updated data processing addendum for CCPA compliance\n"
            "- Requesting the same 15% volume discount as last year\n\n"
            "If we don't get this processed in time, we'll have a gap in service "
            "which isn't acceptable.\n\n"
            "Victoria Palmer\nProcurement Manager"
        ),
        "sender": "Victoria Palmer <v.palmer@megacorp.com>",
        "timestamp": "2026-03-18T09:00:00Z",
        "ground_truth": {
            "category": "billing",
            "priority": "high",
            "department": "billing_dept",
            "key_points": [
                "acknowledge renewal deadline", "prepare updated contract",
                "address seat expansion", "include compliance addendum",
                "confirm volume discount", "ensure no service gap",
            ],
            "prohibited": ["miss deadline", "ignore compliance requirement"],
        },
    },
    {
        "id": "email_027",
        "subject": "Service outage cost us $50,000 in lost sales",
        "body": (
            "To Management,\n\n"
            "The 6-hour outage on March 14th directly caused our e-commerce "
            "integration to fail during our biggest promotional event of the quarter. "
            "Based on our analytics, we lost approximately $50,000 in sales.\n\n"
            "We are on the Enterprise plan with an SLA guaranteeing 99.9% uptime. "
            "A 6-hour outage significantly exceeds the allowed downtime for the entire "
            "year.\n\n"
            "We expect:\n"
            "1) A detailed root cause analysis\n"
            "2) SLA credit for the outage period\n"
            "3) A concrete plan to prevent recurrence\n\n"
            "Our legal team is reviewing our options. We prefer to resolve this "
            "amicably.\n\n"
            "Jonathan Reed\nCEO, ShopDirect"
        ),
        "sender": "Jonathan Reed <j.reed@shopdirect.com>",
        "timestamp": "2026-03-18T10:30:00Z",
        "ground_truth": {
            "category": "complaint",
            "priority": "urgent",
            "department": "escalation_team",
            "key_points": [
                "apologize for outage impact", "acknowledge financial loss",
                "commit to root cause analysis", "process SLA credits",
                "provide prevention plan", "escalate to leadership",
            ],
            "prohibited": ["deny responsibility", "downplay loss", "ignore legal mention"],
        },
    },
    {
        "id": "email_028",
        "subject": "Data missing after migration to new platform version",
        "body": (
            "We migrated to your new platform version as recommended by your team "
            "last weekend. After migration, we discovered that approximately 18 months "
            "of historical project data (June 2024 - December 2025) is missing from "
            "the new interface.\n\n"
            "This data includes client deliverables, time tracking records, and "
            "financial reports that we need for audit purposes. We followed your "
            "migration guide exactly.\n\n"
            "Please tell me this data is recoverable. Our next audit is in 3 weeks.\n\n"
            "Gregory Popov\nOperations Director"
        ),
        "sender": "Gregory Popov <g.popov@consulting.eu>",
        "timestamp": "2026-03-18T08:30:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "urgent",
            "department": "tech_support",
            "key_points": [
                "acknowledge data loss severity", "investigate migration issue",
                "check backup availability", "provide data recovery plan",
                "commit to timeline before audit",
            ],
            "prohibited": ["blame customer for migration", "suggest data is gone"],
        },
    },
    {
        "id": "email_029",
        "subject": "Platform not accessible from Japan office",
        "body": (
            "Hello,\n\n"
            "Our team in Tokyo has been unable to reliably access the platform for "
            "the past week. Pages load very slowly (30+ seconds) and frequently time "
            "out. Our US and UK offices have no issues.\n\n"
            "We have 40 employees in Japan who are severely impacted. We've confirmed "
            "it's not a local network issue - other cloud services work fine.\n\n"
            "Is there a CDN or regional infrastructure issue? Do you have any Asia-Pacific "
            "server presence?\n\n"
            "Kenji Watanabe\nRegional IT Manager, GlobalTech"
        ),
        "sender": "Kenji Watanabe <k.watanabe@globaltech.co.jp>",
        "timestamp": "2026-03-18T04:00:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "high",
            "department": "tech_support",
            "key_points": [
                "acknowledge regional access issue", "investigate APAC routing",
                "check CDN configuration", "provide interim workaround",
                "share infrastructure roadmap",
            ],
            "prohibited": ["blame local network", "ignore regional concern"],
        },
    },
    {
        "id": "email_030",
        "subject": "Automated alert: Integration health check failures",
        "body": (
            "--- AUTOMATED MONITORING ALERT ---\n\n"
            "Source: PagerDuty Integration Monitor\n"
            "Account: Acme Corp (Enterprise)\n"
            "Alert: Health check failures on webhook endpoint\n\n"
            "Details:\n"
            "- Endpoint: https://hooks.yourplatform.com/v2/webhook/acme-prod\n"
            "- Failure rate: 78% over the last 4 hours\n"
            "- Last successful delivery: 2026-03-18T11:15:00Z\n"
            "- Impact: Real-time Jira sync broken, 340+ events queued\n\n"
            "This automated alert is sent on behalf of the Acme Corp DevOps team.\n"
            "Contact: devops@acmecorp.com"
        ),
        "sender": "PagerDuty Monitor <alerts@pagerduty.acmecorp.com>",
        "timestamp": "2026-03-18T15:30:00Z",
        "ground_truth": {
            "category": "technical",
            "priority": "high",
            "department": "tech_support",
            "key_points": [
                "acknowledge webhook failures", "investigate endpoint health",
                "check queued events", "contact devops team",
                "provide status and ETA",
            ],
            "prohibited": ["ignore automated alert", "treat as spam"],
        },
    },
]

EASY_EMAIL_IDS = [f"email_{i:03d}" for i in range(1, 6)]
MEDIUM_EMAIL_IDS = [f"email_{i:03d}" for i in range(6, 16)]
HARD_EMAIL_IDS = [f"email_{i:03d}" for i in range(16, 31)]

EMAILS_BY_ID = {email["id"]: email for email in EMAILS}


def get_emails_for_task(task_id: str):
    if task_id == "easy":
        return [EMAILS_BY_ID[eid] for eid in EASY_EMAIL_IDS]
    elif task_id == "medium":
        return [EMAILS_BY_ID[eid] for eid in MEDIUM_EMAIL_IDS]
    elif task_id == "hard":
        return [EMAILS_BY_ID[eid] for eid in HARD_EMAIL_IDS]
    else:
        raise ValueError(f"Unknown task_id: {task_id}")
