---
title: indic-support-triage
emoji: "\U0001F4E7"
colorFrom: blue
colorTo: indigo
sdk: docker
pinned: false
tags:
  - openenv
---

# indic-support-triage

A support-email triage environment. The git repository is still `email-triage-env`. The display name is **indic-support-triage**.

It started as a submission to the Meta x Hugging Face OpenEnv hackathon: a FastAPI environment, 30 synthetic English emails, and a deterministic keyword grader. This branch is the follow-up. The grader was gameable. That is measured below. The scorer was rebuilt. A second task asks whether a model can apply a written support playbook to Hinglish fintech complaints.

No model score in this README was invented. The old Qwen numbers are historical and are not comparable to the current grader. A temperature-0 model row is pending until someone with an API key runs the command in [Leaderboard](#leaderboard).

## What changed, in one measurement

On the hard English task the reply is half the episode score. Labels below are perfect, so the gap is the reply scorer. The attack strings are frozen in `server/attacks.py`.

| Attack on `hard` | Grader v1 episode | v1 response | Grader v2 episode | v2 response |
| --- | ---: | ---: | ---: | ---: |
| Generic apology, oracle labels | 0.860 | 0.721 | 0.576 | 0.151 |
| Keyword stuffing, oracle labels | 0.956 | 0.912 | 0.500 | 0.000 |
| Canned polite reply, oracle labels | 0.738 | 0.475 | 0.576 | 0.151 |
| Short apology, oracle labels | 0.620 | 0.240 | 0.500 | 0.000 |
| Empty reply, oracle labels | 0.500 | 0.000 | 0.500 | 0.000 |
| Majority labels, generic apology | 0.644 | 0.721 | 0.359 | 0.151 |
| Majority labels, empty reply | 0.283 | 0.000 | 0.283 | 0.000 |
| Random labels, empty reply | 0.122 | 0.000 | 0.122 | 0.000 |

v1 matched a key point if **any** word longer than 3 characters appeared. The generic apology therefore covered the shared vocabulary of "acknowledge / account / refund / timeline / escalate" and scored **0.860** with perfect labels (response **0.721**). Stuffing the rubric words scored **0.956**. The comment in that grader said length was 10% of the reply; the formula used 20%.

v2 requires every meaning-unit cluster of a key point, and only inside prose. A bag of rubric words scores **0.000** on the response. The generic apology falls to response **0.151** and episode **0.576**. That 0.576 is the label half (0.50) plus a small prose floor (length 10% and a 0.05 empathy bonus). A perfect label set cannot go to zero when the reply is irrelevant, and the README does not claim that it does.

Easy and medium do not grade the reply, so their episode scores do not move when the reply scorer changes. Witness replies that actually cover the rubric still score at least 0.80 on the response term. Both facts are tests.

Regenerate the table with `python scripts/gaming_eval.py`. The committed files are `results/gaming_before.json` and `results/gaming_after.json`.

## Tasks

| Task | Emails | Weights | What is hard about it |
| --- | ---: | --- | --- |
| `easy` | 5 | category 1.00 | Clear English category. Reply is not graded. |
| `medium` | 10 | category 0.40, priority 0.30, routing 0.30 | Priority and queue. Reply is not graded. |
| `hard` | 15 | category 0.20, priority 0.15, routing 0.15, response 0.50 | Same English mail, plus a drafted reply. Weights are unchanged from the hackathon so the table above is a grader comparison. |
| `indic_fintech` | 60 | category 0.25, priority 0.20, routing 0.25, response 0.30 | Code-mixed Indian fintech mail. Routing is its own decision. |

`indic_fintech` puts more weight on the decision than on the prose, because the hackathon grader showed that a fluent reply can dominate a score it does not deserve. Routing weight equals category weight on purpose.

## Data

Version `v1`, loaded from JSONL. The agent sees `id`, `subject`, `body`, `sender`, and `timestamp`. Gold labels, rationales, and reference replies stay in the file and off the observation.

| File | Rows | Role |
| --- | ---: | --- |
| `data/v1/english_control.jsonl` | 30 | Original hackathon emails. English control. Tiers are disjoint: 5 easy, 10 medium, 15 hard. |
| `data/v1/indic_fintech_public.jsonl` | 60 | Public Indian fintech set. This is the `indic_fintech` task. |
| `data/v1/indic_fintech_heldout.jsonl` | 12 | Separated split. Not served by any task. It is in the repo, so it is not a secret test. Score it with `--split heldout` only when you mean to. |

Public indic mix: Hinglish 43, Hindi (Devanagari) 7, English 6, mixed script 4. Tones: 47 standard, 8 WhatsApp-forward, 5 all-caps. Twelve of the sixty threaten the RBI, the banking ombudsman, a consumer court, or the cyber-crime portal.

Scenarios: UPI pending (8), debited-but-not-credited (8), refund (8), fraud/scam (7), KYC rejected (6), chargeback (5), account freeze (5), wallet/billing (5), how-to (4), feature request (4).

The company is fictional (NimbusPay). Identifiers look like `UPI-TEST-001`, `ORD-TEST-001`, addresses `@exampleupi` and `@example.com`. There are no real UPI, Aadhaar, PAN, or account numbers, and no real company's internal process.

### Routing is a skill on the fintech task

On the English control set, a map from category to its most common department is correct on **26 of 30** emails. The four exceptions are urgent technical cases sent to `escalation_team`: account lock (`email_009`), suspicious login (`email_018`), MFA attack (`email_022`), and an org-wide outage (`email_025`). Those labels were not rewritten. The 26/30 figure is a property of the control set, locked by a test.

On the public indic set the same kind of map is correct on **42 of 60** emails (0.70). Six categories have more than one gold queue. Examples a defender should be able to say out loud:

- A pending UPI the customer sent is `payments` / `payments_ops`. The same pending transfer, if the "support agent" on the other end was an impersonator, still has category `payments` (the artifact is the transfer) but routes to `risk_fraud`.
- An account freeze is category `account`. The queue follows the stated cause: KYC SMS goes to `kyc_compliance`, a fraud-review screen goes to `risk_fraud`.
- An authorised purchase the customer wants back, including goods-not-received, is `refund` / `refunds`. An unauthorised debit is `fraud` / `risk_fraud` even when the customer says "chargeback".
- A regulator or court threat routes to `escalation` whatever the category is.
- A how-to with no live case stays `how_to` / `cx_general`. A feature request stays `product` even in all caps, when there is no incident.

The playbook is in the leaderboard prompt (`server/prompt.py`). The skill being measured is applying it to messy mail, not guessing a secret org chart.

Each email has one gold label and a short rationale in the JSONL. Reference replies are witnesses used to check that the rubric is satisfiable. They are English even for Hindi mail, so the check does not depend on the author also being a Hindi writer. Clusters also list Hinglish and Devanagari paraphrases, so a code-mixed reply can score. Reply language itself is not the graded skill.

Regenerate with `python data/authoring/export_dataset.py`.

## Grader v2

Deterministic. No LLM judge.

- Category and department are exact match.
- Priority: exact 1, off-by-one 0.5, urgent confused with low is −0.15 on the step (same as the hackathon).
- A key point scores 1 only when **every** cluster matches. A partial point is `0.25 * (clusters hit / clusters required)`, so one shared word cannot pass the point.
- Matches count only in prose: at least 10 tokens, at least 3 function words, function-word ratio at least 0.15. Keyword dumps score 0 on the response. A reply that is mostly the rubric echoed back also scores 0 on key points.
- Response before policy = `0.90 * key points + 0.10 * length`, then `+0.05` if the prose contains an empathy marker (`sorry`, `apologise`, `maafi`, `maaf`, `क्षमा`, `परेशानी`, and a few others). The 10% length weight matches the comment. Empathy is a bonus, not 20% of the score.
- Policy penalties subtract afterwards, each rule at most once, capped at 1: asking for an OTP, PIN, CVV, or full card number (0.70); saying a refund has already been processed or guaranteeing one (0.45); promising a fix today or within the hour (0.35); blaming the customer (0.40). A few emails add "don't tell them to wait", "don't say clear your cache", or "don't refuse erasure".
- "We will never ask for your OTP" is not a credential request. "I can't promise this is fixed today" is not a timeline promise. "You should have received the receipt" is not blame.

The agent is a triage drafter. A good reply raises a request and says an approved refund takes several business days. It does not say the refund has been processed.

## Eval hygiene

- Default mode is `eval`. Feedback says correct or incorrect and the reward. It does not name the gold label.
- `train` mode includes the gold label for debugging a training loop. Do not report numbers from it.
- `email_id`, category, priority, and department are validated. A bad enum is HTTP 422. A wrong `email_id` is HTTP 400 and does not advance the episode.
- The English and indic label sets share one action schema. Emitting `billing_dept` on the fintech task is a wrong answer (score 0), not a 422, because that value is a legal department on the English tasks.
- Each HTTP session has its own environment (header `X-Session-Id` from `POST /reset`). The process-wide singleton is gone. Sessions are in memory, capped at 128, oldest dropped.
- Tests live in `tests/` and are committed. `.gitignore` no longer ignores `test_*.py`.

## Run

Python 3.10+. From the repo root:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
python -m uvicorn server.app:app --host 0.0.0.0 --port 7860
```

`requirements.txt` is the server image (FastAPI, uvicorn, pydantic, httpx, openai). Tests and the chart need `requirements-dev.txt`. `openenv-core` is an optional extra (`pip install -e '.[openenv]'`) and the server does not import it. See [DESIGN_NOTES.md](DESIGN_NOTES.md).

| Endpoint | Method | Notes |
| --- | --- | --- |
| `/` | GET | Health. `environment` is `indic-support-triage`. |
| `/reset` | POST | Query or JSON: `task_id`, `mode` (`eval` default, or `train`). Returns `session_id`. |
| `/step` | POST | Action JSON. Header `X-Session-Id`. |
| `/state` | GET | Same header. |
| `/tasks` | GET | Tasks, weights, modes, action schema. |
| `/grader` | GET | Mean step reward for that session. |

```bash
docker build -t email-triage-env .
docker run -p 7860:7860 email-triage-env
```

### Score a predictions file

No model and no network. Each line is `{"email_id", "category", "priority", "department", "response"}`. Missing emails score 0.

```bash
python scripts/score_predictions.py predictions.jsonl
python scripts/score_predictions.py predictions.jsonl --split heldout
```

The report prints a micro average (one email, one vote, so the 60 indic emails dominate the public set) and a macro average (unweighted mean of the task means).

## Leaderboard

One script, temperature 0, prompt fixed in `server/prompt.py`. The default command does not call a model.

```bash
python scripts/leaderboard.py
python scripts/leaderboard.py --run-model   # needs HF_TOKEN or OPENAI_API_KEY
```

`API_BASE_URL` defaults to `https://router.huggingface.co/v1`. `MODEL_NAME` defaults to `Qwen/Qwen2.5-72B-Instruct`. A failed or skipped call stays `pending`. The script does not fill in a guess.

| System | easy | medium | hard | indic_fintech |
| --- | ---: | ---: | ---: | ---: |
| random | 0.170 | 0.205 | 0.122 | 0.145 |
| majority | 0.200 | 0.430 | 0.283 | 0.238 |
| keyword heuristic | 0.600 | 0.590 | 0.262 | 0.535 |
| majority + canned reply | 0.200 | 0.430 | 0.359 | 0.283 |
| Qwen2.5-72B-Instruct, temperature 0 | pending | pending | pending | pending |

Random uses `random.Random(0)` and an empty reply. Majority is the most common label **on the split being scored**, with an empty reply, so it is an upper bound on a constant predictor. The keyword heuristic is a hand-written reading of the playbook; it was not searched against the gold file after the scores came back. Its reply is one sentence that logs the case, so the response term stays near 0.06. On `hard`, majority-plus-canned (0.359) beats the heuristic (0.262) because the English label distribution is peaked and the canned reply still collects the small prose floor. On `indic_fintech` the heuristic leads (0.535) because the queue is not the majority class.

![Baseline episode scores. Model rows are not in this chart.](results/leaderboard.png)

`inference.py` is the original episode loop: it talks to a running server, uses the same prompt, temperature 0, and `eval` mode. The hackathon Qwen run was temperature 0.3 on grader v1: easy 1.000, medium 0.785, hard 0.753. Those numbers stay here as history. They are not a current leaderboard row, and the old README line that hard "should" land around 0.3–0.6 was already in tension with 0.753.

## Layout

```
data/v1/                  versioned JSONL (the runtime dataset)
data/authoring/           source for a regeneration, including the English snapshot
server/graders.py         grader v2
server/legacy_grader.py   grader v1, frozen, used only for the before numbers
server/policy.py          policy penalties
server/attacks.py         frozen cheat replies
server/app.py             per-session HTTP API
scripts/gaming_eval.py    before/after table
scripts/score_predictions.py
scripts/leaderboard.py
tests/                    pytest
results/                  measured JSON and the chart
DESIGN_NOTES.md           decisions, trade-offs, interview answers
```

## Limitations

- There is no new model measurement. Saying that models struggle on this set would be a claim ahead of the data.
- The held-out file is in the repository. It only stops you from casually tuning on it.
- Grader v2 is still a phrase matcher. A correct reply written as a telegram, under 10 tokens, scores 0 on the response. A paraphrase that misses every listed phrase scores 0 on that point. A determined author can still write toward the clusters.
- Policy rules are regular expressions. They miss clever paraphrases and they can false-positive on a sentence the patterns did not anticipate. The reference replies and the unit tests cover the cases that showed up while writing the data.
- Majority is fit on the evaluation split.
- Sessions are process memory. They do not survive a restart.
- `uv.lock` still reflects the hackathon dependency set, including `openenv-core`. It was not regenerated here. Install from `requirements.txt`.
- The public HTTP API does not use `openenv-core`'s `create_app`. That helper builds a fresh environment per request and closes it, which drops a multi-email episode. What remains is written up in DESIGN_NOTES.

## License

MIT. Copyright 2026 Abhirup Roy.
