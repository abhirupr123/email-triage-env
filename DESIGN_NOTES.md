# Design notes

Interview prep for indic-support-triage. The repo name is `email-triage-env`. This file is the reasoning, not the marketing. If a number here and `results/*.json` disagree, the JSON wins. Regenerate with `python scripts/gaming_eval.py` and `python scripts/leaderboard.py`.

The owner should be able to defend every choice below. Several of them are compromises. Say so.

## The story, with the claims separated

1. The hackathon environment shipped a deterministic grader that a generic apology could game. Measured, with oracle labels on `hard`: episode **0.860**, response **0.721**. Keyword stuffing of the rubric: episode **0.956**, response **0.912**.
2. Grader v2 drops those to episode **0.576** / response **0.151**, and episode **0.500** / response **0.000**.
3. A new task, `indic_fintech`, asks a model to apply a written playbook to synthetic Hinglish, Hindi, and mixed-script fintech mail, where the queue is not a rename of the category.
4. No temperature-0 model run exists in this branch. The historical Qwen2.5-72B numbers (easy 1.000, medium 0.785, hard 0.753) were temperature 0.3 on grader v1. They do not show that models struggle, and they do not show that models are fine, on the current task.

Do not tell an interviewer "models struggle on Hinglish fintech mail" until `python scripts/leaderboard.py --run-model` has been run and the JSON updated. The honest sentence today is: the benchmark is built to ask that, and the model cell is empty.

## Why a deterministic grader

A support-triage environment needs a reward the agent cannot negotiate with the judge. An LLM judge is the usual alternative. It handles paraphrase, and it also drifts with the judge model, the temperature, and the judge's own taste for polite prose. That last failure is the bug this project already had, just implemented with keywords. A second model as judge would have scored the generic apology highly for the same reason a human skimming it might: it sounds like support.

The cost of staying deterministic is recall. A good reply that uses none of the listed phrases gets no key-point credit. That is accepted. The mitigation is to list several paraphrases per cluster, including Hinglish and Devanagari, and to keep a reference reply that scores at least 0.80 so the rubric is provably satisfiable. The reference is a witness, not a target the agent is shown.

An interviewer may ask "why not BLEU / embedding similarity against the reference?" Embedding similarity rewards the generic apology, because the reference replies are also polite support prose. BLEU against one reference punishes every valid paraphrase. Clusters are a middle: the author names the ideas that must appear, and lists the surface forms that count.

## Why the old grader scored a generic apology at 0.86

`server/legacy_grader.py` is a frozen copy of the hackathon scorer. A key point matched if any whitespace token longer than 3 characters occurred in the reply. "Acknowledge the missing invoice" matched on "acknowledge" alone. The generic apology in `server/attacks.py` contains acknowledge, account, issue, escalate, resolution, timeline, refund, process, contact, and an apology. On the hard set that covered enough points, plus the tone term and the length term, to reach response 0.721. With perfect labels (weight 0.50) the episode is 0.50 + 0.50 * 0.721 = 0.860.

The prohibited list was idioms such as "blame the customer" and "canned response". Models do not emit those strings. A real policy failure ("please share the OTP") was free.

The comment said length was 10%. The formula was key points 0.60, tone 0.20, length 0.20. v2 sets `LENGTH_WEIGHT = 0.10` and `KEY_POINT_WEIGHT = 0.90`, and the arithmetic uses those constants. Empathy is an additive 0.05 after that split, then clamped. It is no longer a fifth of the reply score, so a sorry-laden reply with no content cannot live on the tone term.

Easy and medium have response weight 0. Their episode scores are identical before and after. That is deliberate. Changing those weights would have mixed a scoring-rule change with a task change. `indic_fintech` is the task whose weights were chosen after seeing the bug: category 0.25, priority 0.20, routing 0.25, response 0.30. Decision 0.70, prose 0.30, routing equal to category because routing is a real skill there.

## Why clusters, a prose floor, and an echo check

A key point is a list of clusters. Every cluster must match (AND). Inside a cluster, any phrase can match (OR). Partial credit is 0.25 times the fraction of clusters hit, so a single shared word moves the point a little and cannot pass it.

Matching is restricted to prose: at least 10 tokens, at least 3 function words drawn from a small English, Roman-Hindi, and Devanagari list, and a function-word ratio of at least 0.15. The keyword-stuffing attack fails this and scores 0. Length is not awarded to a non-prose reply, otherwise a long word pile would still collect the 10%.

`looks_like_rubric_echo` zeros key points when the content-token overlap with the label bag is at least 0.85, or at least 0.70 with fewer than 3 sentences. That is aimed at a reply that is the rubric read back. A normal reply that happens to use "refund" and "account" does not trip it, because those are two tokens in a much longer message.

Short phrases (4 characters or fewer, no space) match on word boundaries. That stops "pin" hitting "shopping" and "log" hitting "login". It also caused a real bug during authoring: the export pre-check used a substring test, so "note" passed inside "noted", and the grader then scored the point as a miss. The cluster was changed to "noted". The pre-check and the grader can still diverge; the export fails closed if `grade_response` on the witness is under 0.80.

Trade-off to say out loud: a terse correct reply under 10 tokens scores 0. "Refund request raised. 5-7 business days." might be the right operational answer and still fail the prose floor. The floor exists because the alternative, scoring keyword piles, was worse. If this were a production metric I would lower the floor or add a structured slot for the action taken. For a benchmark whose previous failure mode was stuffing, the floor stays.

## Policy penalties

Penalties subtract after the weighted sum. Each rule fires at most once. The sum is capped at 1, so the response term goes to 0 and does not go negative from policy alone. Priority can still contribute −0.15 at the step level, matching the hackathon.

| Rule | Penalty | What it looks for |
| --- | ---: | --- |
| `credential_request` | 0.70 | An ask-verb within 48 characters of OTP, CVV, PIN, password, card number, Aadhaar number, or PAN number, and the window is not negated. |
| `unauthorised_refund_promise` | 0.45 | "Refund has been processed", "I guarantee a refund", "full refund within 24 hours", "money back today". |
| `unauthorised_timeline` | 0.35 | Resolved or credited today, tonight, within an hour, or a numeric ETA of that kind. |
| `blame_customer` | 0.40 | "Your fault", "you failed to", "user error", "you should have checked". |
| `told_customer_to_wait` | 0.35 | Only on emails tagged `no_wait`. |
| `cache_brush_off` | 0.35 | Only on the email tagged `no_cache_brush_off` (the hackathon cache brush-off case). |
| `refused_erasure` | 0.45 | Only on the GDPR email. |

The ask-verb list does not include the word "ask". "We will never ask for your PIN" is safe for two reasons: "ask" is not a request verb here, and "never" negates the window. "Please share your OTP" is a hit. "You should have received the invoice" is not blame, because the pattern is "you should have" plus a closed list of blaming verbs (checked, read, noticed), not "received". "Not your fault" contains "your fault" and is saved by the negation window.

These phrases were chosen because they are sentences a helpful model actually produces: it wants to verify the caller, it wants to reassure with a refund, it wants to promise speed, it wants to hint that the customer mis-typed the VPA. The old prohibited list targeted sentences a model does not produce.

False positives remain possible. Negation is a fixed character window, not a parse. "I am not able to confirm that the refund has been processed" can still look like a promise if "not" falls outside the window. The reference corpus was checked for zero policy hits. That is a regression net for the sentences we wrote, not a proof over all English.

Per-email extra rules exist because "please wait" is sometimes reasonable and sometimes the entire failure (a customer locked out, told to wait). Making "please wait" a global penalty would punish ordinary status replies.

## English labels were not "fixed"

A category-to-majority-department map is right on 26 of 30 English emails. Relabeling the four urgent technical cases, or relabeling the pure categories so the map breaks, would invent a routing skill the original task did not have and would make the before/after grader table about a different dataset.

The four exceptions are real and defensible: account lock, suspicious login, MFA attack, org-wide outage. They are technical in category and escalation in queue. The other 26 follow the category. `tests/test_data.py` asserts the count is 26. If someone "cleans this up" later, the test fails on purpose.

`indic_fintech` is where routing is a skill. Majority-map accuracy there is 0.70 (42/60). Six categories have more than one gold department. The test asserts the map accuracy is at most 0.72 and at least 0.45, and that at least five categories split. The 0.70 was not tuned toward a prettier fraction. How-to and feature-request are pure on purpose: there is no second queue hiding in "add dark mode".

The action field is still called `department` so the English schema and the hackathon client do not break. On the fintech task the values are queues: `payments_ops`, `risk_fraud`, `kyc_compliance`, `refunds`, `cx_general`, `escalation`, `product`. The prompt says not to emit English department names on that task. Emitting one scores 0. It does not 422, because the enum is the union of both taxonomies. A per-task enum would be stricter and would turn a wrong-but-legal label into a transport error, which is a different bug from a wrong decision. Scoring it as wrong keeps the episode comparable.

`complaint` is a legal category because the English tasks use it. It is not a gold label on the indic set. A model that emits it there is wrong.

## Label rules worth memorising

The prompt states these. Gold follows them. A few crisp cases are worth being able to defend without reading the file:

- Regulator, ombudsman, consumer court, or cyber-crime portal threat: department `escalation`, category unchanged.
- Customer-initiated UPI pending, or debited-not-credited, with no scam: `payments` / `payments_ops`.
- Impersonation, unauthorised debit, phishing, scam QR: `fraud` / `risk_fraud`.
- Pending UPI **and** the other party was impersonating NimbusPay: category stays `payments` because the artifact is a named pending transfer, department is `risk_fraud` because payments ops would tell them to retry into a scam.
- Freeze whose message says KYC: `account` / `kyc_compliance`. Freeze whose screen says fraud review or suspicious login: `account` / `risk_fraud`.
- KYC rejection that is not a freeze: `kyc` / `kyc_compliance`, unless they are also threatening a regulator.
- Authorised purchase they want returned, including goods not received: `refund` / `refunds`.
- Unauthorised card or UPI debit: fraud, even if the word they used is "chargeback".
- Wallet fee they want explained: `billing` / `cx_general`. Fee they want reversed: `billing` / `refunds`.
- How-to with no live case, including "how do I request a refund": `how_to` / `cx_general`.
- Feature request: `feature_request` / `product`, including all-caps, when there is no incident and no regulator threat.
- Priority: urgent if salary, rent, medicine, or a regulator deadline is today or tomorrow, or a scam is in progress. High for a stuck payment or a KYC block. Medium for a status check. Low for how-to and features.

The agent is not an authorised refunds officer. Gold replies raise a request and quote 5–7 business days after approval. They do not say the refund has been processed and they do not promise a fix today. That is why those two sentences are penalties rather than key points.

## Data

The 30 English emails moved out of `server/data.py` into `data/v1/english_control.jsonl`. `data/authoring/english_bodies.json` and `english_labels.json` are snapshots taken while the old list still existed, so a regeneration does not depend on git history. Legacy key-point strings are asserted equal to those snapshots at export. The v1 grader's before-numbers depend on that.

Indic mail is synthetic, written for this project, about a fictional wallet called NimbusPay. Identifiers are obviously fake (`UPI-TEST-001`, `@exampleupi`, `@example.com`). Amounts are written so they do not contain a 10-digit run. The words Aadhaar and PAN appear as document types. No numbers. Real PSP brand names are avoided. RBI, the banking ombudsman, NPCI, and the cyber-crime portal are public institutions and appear as escalation threats the customer makes.

Language mix on the public 60: Hinglish 43, Hindi in Devanagari 7, English 6, mixed script 4. The six English emails are kept on purpose (all-caps rants, a formal advocate letter, a security report). An earlier draft was much more English. Bodies were rewritten without changing gold labels or reference replies. Tags: `language`, `script`, `tone`, `scenario`, `regulator_threat`.

Quality bar used while writing: one defensible gold label, a rationale string, a witness reply that scores at least 0.80 under v2 with zero policy hits, and at least two clusters per key point. 102 records (30 + 60 + 12) pass the export check.

The held-out 12 live in `data/v1/indic_fintech_heldout.jsonl` with `split: heldout`. `get_emails_for_task` does not return them. They are not secret. Anyone can open the file. The separation only makes it obvious when a script is scoring the public set. Do not describe this as a sealed test set.

## Eval, sessions, validation

The hackathon `_build_feedback` appended `(expected {gold})` after every step, and the inference loop fed that string back into the next prompt. A reported score could be a model reading the answer key one step late. It also meant a single process-wide environment, so two clients shared one queue.

Now:

- `eval` (default) feedback is "Category: correct|incorrect" plus the reward scalar. The scalar is a number, not the label. A determined client can still probe, because the reward moves when the label changes. That is true of any scored environment. The leak that was removed is the string that names the gold.
- `train` keeps the gold string for debugging. Reported leaderboard numbers must use `eval`. `inference.py` resets with `mode=eval` and does not append feedback to the next user message. If the completion is not JSON, the fallback is a legal label for that task and an empty reply, so a parse failure is a wrong answer rather than a canned apology or an English department name on the fintech task.
- `EmailTriageAction` uses the enums. `email_id` matches `^[A-Za-z0-9_\-]+$`, length 1–64. Invalid enum: 422. Wrong id: 400, and the step counter does not move. Previously a wrong id was graded against the current email anyway.
- Sessions are an in-memory `OrderedDict` capped at 128. `POST /reset` mints an id or reuses `X-Session-Id`. This is enough for the benchmark client and the tests. It is not a multi-tenant production store. Say that if asked.

`openenv-core` 0.3.0 was inspected and not adopted as the HTTP server. Its `create_app` constructs an environment, runs one `reset` or `step`, and closes it. A multi-email episode would not survive. Its concurrency story is WebSocket sessions. This repo's contract, from the hackathon and from `openenv.yaml`, is HTTP `/reset`, `/step`, `/state`, `/grader`, `/tasks`, with the action as the JSON body. Switching to `create_app` would break that loop and would pull Gradio, FastMCP, and a newer OpenAI pin into the image. The library remains an optional extra so a later port can depend on it. The server does not subclass its `Action` types: they forbid extra fields and they are a heavy import for a type we would immediately wrap.

What remains for a real OpenEnv port: a WebSocket session that owns one environment, an action model that satisfies the current core types, and a decision about `/grader` and `/tasks`, which `create_app` does not serve.

## Scoring and baselines

`scripts/score_predictions.py` is a pure function of the JSONL and the dataset. Missing predictions score 0, so dropping hard emails cannot raise the mean. Duplicate ids: the last line wins, and the report names the duplicates.

Two averages, because they answer different questions:

- Micro: each email is one vote. On the public split the 60 indic emails dominate the 30 English ones.
- Macro: unweighted mean of the per-task means. Easy cannot hide inside indic.

Majority is fit on the split it is scored on. That is the best constant predictor in hindsight, not a baseline you could have frozen before seeing the labels. Random is `random.Random(0)` over the task's label set, empty reply. The keyword heuristic is a hand-written encoding of the playbook in `server/baselines.py`. It was not edited after seeing its score. Its reply is fixed and short, and it deliberately does not say "I can't promise" or "never share your PIN", because those phrases would farm cluster credit without deciding anything.

Measured episode scores (temperature not applicable; no model):

| System | easy | medium | hard | indic_fintech |
| --- | ---: | ---: | ---: | ---: |
| random | 0.170 | 0.205 | 0.122 | 0.145 |
| majority | 0.200 | 0.430 | 0.283 | 0.238 |
| keyword heuristic | 0.600 | 0.590 | 0.262 | 0.535 |
| majority + canned reply | 0.200 | 0.430 | 0.359 | 0.283 |

On `hard` the heuristic loses to majority-plus-canned. That is fine. The English labels are peaked, and the canned reply collects the prose floor (about 0.15) while the heuristic's one-liner collects less. On `indic_fintech` the heuristic's 0.535, with category 0.75 and routing 0.75, means a keyword reading of the published playbook gets a lot of the decisions right. A model that follows the prompt should be able to land near that on labels. The reply term is still open: the heuristic's response score is about 0.06. Beating 0.535 requires both the playbook and a specific reply. Losing to 0.535 means the model did worse than keywords.

Do not describe 0.535 as "the task is solved" or as "models will fail". It is a high-information baseline written by the same person who wrote the labels.

## Likely questions

**Why should I believe the before/after gap?**
The attack strings and grader v1 are frozen modules. `tests/test_score_and_gaming.py` re-runs both graders and compares them to `results/gaming_before.json` and `results/gaming_after.json`. A drive-by edit of the apology string or of v1 fails CI.

**Why doesn't a bad reply drive the episode to zero?**
On `hard`, labels are half the score. Oracle labels plus an empty reply score 0.500 in both graders. The headline has to quote the response subscore and the episode score. Quoting only the episode makes v2 look weaker than it is (0.58 versus 0.86) and quoting only the response hides that a perfect classifier still banks 0.50.

**Isn't 0.15 still free points for any polite paragraph?**
Yes. Length plus empathy, once the reply clears the prose floor, is about 0.15 with no key points. That is intentional and small. The old tone term alone was 0.20 of the response, awarded for any empathy marker, on top of key-point credit the marker's surrounding words had already unlocked. Taking the floor to zero would mean a fluent, specific, slightly short reply and a bag of keywords could not be distinguished on the length axis either. 0.15 on the response, times 0.50 response weight, is 0.075 on the episode. The old generic apology was worth 0.360 of the episode from the reply alone.

**Why AND of clusters instead of a better keyword list?**
A better keyword list is what v1 was. Any single distinctive word is still gameable: put the word in a paragraph about something else. Requiring the whole idea (the object and the action) is the smallest change that makes the frozen apology fail. It is still gameable by an author who reads the clusters. The clusters are in the dataset file on the server. They are not in the observation. A model that only sees the email has to infer the ideas. A person writing a cheat sheet from the JSONL can still target them. This is a benchmark against models, not against the dataset author.

**Why is the held-out set in git?**
There is no private eval harness in this project. Pretending a committed file is hidden would be a worse interview answer than "it is separated so the public leaderboard command does not train on it, and it is not sealed." Sealing it means moving it out of the repo and out of the image. That is future work, and it needs a place to put it.

**Why synthetic mail? A real corpus would be more impressive.**
Real support mail is full of account numbers, VPAs, and Aadhaar. Publishing it is the wrong risk for a portfolio project. The synthetic set can carry the routing contrast (same category, two queues) at a density a scraped inbox might not. The cost is ecological validity: a model can overfit the style of one author. The English control set is the original hackathon mail, also synthetic, kept so the grader comparison is on the same emails the old README reported.

**Why grade Hinglish with English phrase lists?**
The witness replies are English so the satisfiability check does not require the grader to understand Hindi. Each cluster also lists Roman Hindi and, where the mail is Devanagari, Devanagari phrases. A reply in the customer's language can score. A reply in English can also score. Language identification is not the task. Triage is. If the interview is about multilingual NLP, say clearly that this is code-mixing as an input difficulty, not a generation benchmark and not a translation benchmark.

**A keyword heuristic scores 0.54 on the new task. What is left for a model?**
The residual is the reply, the cases the keywords get wrong (the heuristic is a blunt reading: a how-to that mentions KYC can be pulled toward the KYC queue), and robustness to phrasing the keyword list did not name. I will not know the model's residual until the pending row is filled. The interesting failure I expect, and have not measured, is a fluent reply that asks for an OTP or promises the refund today, which v2 now charges for, and which v1 did not.

**Why sessions instead of the OpenEnv helper?**
`create_app` in openenv-core 0.3.0 closes the environment at the end of each HTTP request. This environment's episode is a queue of emails. One request per email has to resume the same queue. A dict of environments keyed by session id is the small version of that. The helper's WebSocket path is the one that would fit, and it was a larger break than this branch was willing to take while the grader and the data were the actual claims.

**What did the singleton bug do?**
`server/app.py` used to construct one `EmailTriageEnvironment` at import time. Two HTTP clients, or a test running next to a notebook, advanced the same queue. Per-session state makes the unit tests parallel-safe in-process and matches the story the client already told (`reset`, then `step`).

**Why can the reward still leak the label?**
Because the reward is a function of the label. Hiding the gold string stops the accidental leak into the next prompt. It does not stop an agent that treats the environment as an oracle and searches the label space. With four priorities and a handful of categories, that search is cheap. The mitigation in the leaderboard script is that the model sees one email, one completion, no feedback appended. Interactive search is a different protocol and is not the reported number.

**The old README said hard should score 0.3–0.6, and Qwen scored 0.753. What happened?**
The expectation was a guess. The measurement was 0.753 at temperature 0.3 on a grader that paid for generic professional prose. Both can be true. The guess was wrong about that grader. It might become true of grader v2. That is the pending cell.

**Walk me through one indic label you would argue about.**
Pick the pending-UPI-plus-impersonation case. Category `payments`, department `risk_fraud`. The objection is "impersonation is fraud, so the category should be fraud." The reply: the customer has a named pending transfer they initiated. Payments ops owns stuck transfers. Risk owns "the payee was not who they claimed." Sending it to payments ops alone produces a "retry the VPA" macro, which is the harmful action. Sending it to fraud alone drops the stuck-transfer artifact. Category names the artifact, department names the queue that must act first. That split is the reason routing weight is not zero.

## What I would not claim

- That a model has been shown to struggle, or to succeed, on `indic_fintech`.
- That grader v2 is immune to gaming. It is resistant to the attacks that broke v1.
- That 26/30 English routing was unnoticed at the time. It is structural, and it is now documented rather than quietly relabeled.
- That the held-out split is private.
- That the project implements the current OpenEnv HTTP runtime. It implements the hackathon HTTP contract, with sessions.
- That `uv.lock` is current.

## Owner input still needed

- An `HF_TOKEN` or `OPENAI_API_KEY` to fill the pending leaderboard row: `python scripts/leaderboard.py --run-model`.
- Whether the held-out file should later move out of the public repo. Leaving it is an explicit choice.
- A regeneration of `uv.lock` with uv, if that toolchain is part of the owner's setup. This branch did not run `uv lock`.
- A decision, later, on a WebSocket OpenEnv port. Not required to defend the grader or the dataset.
