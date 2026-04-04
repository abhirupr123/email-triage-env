---
title: EmailTriageEnv
emoji: "\U0001F4E7"
colorFrom: blue
colorTo: indigo
sdk: docker
pinned: false
tags:
  - openenv
---

# Email Triage Environment (EmailTriageEnv)

A real-world **customer support email triage** environment built on the OpenEnv spec.
An AI agent must process a queue of incoming support emails — classifying them by
category, assigning a priority level, routing to the correct department, and
(for the hard task) drafting an appropriate customer response.

## Motivation

Email triage is one of the most common and costly operational tasks across
industries. Companies spend millions annually on manual classification and
routing. This environment provides a standardised benchmark to train and
evaluate AI agents on this practical task, with deterministic grading and
shaped reward signals.

---

## Action Space

Each step the agent submits an **EmailTriageAction**:

| Field        | Type            | Required | Description                                                                 |
| ------------ | --------------- | -------- | --------------------------------------------------------------------------- |
| `email_id`   | `str`           | Yes      | ID of the email being triaged                                               |
| `category`   | `str` (enum)    | Yes      | `billing`, `technical`, `general`, `complaint`, `feature_request`           |
| `priority`   | `str` (enum)    | Yes      | `low`, `medium`, `high`, `urgent`                                           |
| `department` | `str` (enum)    | Yes      | `billing_dept`, `tech_support`, `general_support`, `escalation_team`, `product_team` |
| `response`   | `str` or `null` | Hard only | Drafted customer response                                                  |

## Observation Space

Each step returns an **EmailTriageObservation**:

| Field              | Type    | Description                              |
| ------------------ | ------- | ---------------------------------------- |
| `email_id`         | `str`   | Current email identifier                 |
| `subject`          | `str`   | Email subject line                       |
| `body`             | `str`   | Full email body                          |
| `sender`           | `str`   | Sender name and address                  |
| `timestamp`        | `str`   | ISO-8601 timestamp                       |
| `pending_count`    | `int`   | Remaining emails in queue                |
| `step`             | `int`   | Current step number                      |
| `task_id`          | `str`   | Active task identifier                   |
| `require_response` | `bool`  | Whether a response draft is required     |
| `feedback`         | `str`   | Feedback from the previous action        |
| `done`             | `bool`  | Whether the episode is complete          |
| `reward`           | `float` | Reward from the previous action          |

---

## Tasks

| Task     | Emails | Graded On                                                   | Difficulty | Description                                      |
| -------- | ------ | ----------------------------------------------------------- | ---------- | ------------------------------------------------ |
| `easy`   | 5      | Category (100%)                                             | Easy       | Clear-cut single-issue emails                    |
| `medium` | 10     | Category (40%) + Priority (30%) + Routing (30%)             | Medium     | Ambiguous cases with multi-faceted issues         |
| `hard`   | 15     | Category (20%) + Priority (15%) + Routing (15%) + Response (50%) | Hard  | Complex multi-issue emails with response drafting |

### Expected Difficulty

- **Easy**: A frontier model should score 0.8 - 1.0
- **Medium**: Scores around 0.5 - 0.8 due to ambiguous categories and priorities
- **Hard**: Scores around 0.3 - 0.6 — response quality is hard to maximise

---

## Reward Function

Rewards are computed **per step** (not just end-of-episode), providing continuous signal:

- **Category match**: Exact match = full weight; wrong = 0
- **Priority match**: Exact = full weight; off-by-one = half weight; wrong = 0.
  Special penalty: urgent misclassified as low (or vice versa) incurs -0.15
- **Department match**: Exact = full weight; wrong = 0
- **Response quality** (hard task): scored on key-point coverage (60%), empathy/tone (20%), length appropriateness (20%), minus penalties for prohibited content

**Episode score** = mean of per-step rewards, clamped to [0.0, 1.0].

---

## Setup & Usage

### Prerequisites

- Python 3.10+
- No GPU required, runs on CPU with minimal RAM

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Server Locally

```bash
python -m uvicorn server.app:app --host 0.0.0.0 --port 7860
```

The server exposes:

| Endpoint       | Method | Description                     |
| -------------- | ------ | ------------------------------- |
| `/`            | GET    | Health check                    |
| `/reset`       | POST   | Reset environment (param: `task_id`) |
| `/step`        | POST   | Submit triage action            |
| `/state`       | GET    | Current environment state       |
| `/tasks`       | GET    | List available tasks            |
| `/grader`      | GET    | Episode score [0.0, 1.0]       |

### Run the Baseline Inference

```bash
# Set environment variables
export API_BASE_URL="https://router.huggingface.co/v1"
export MODEL_NAME="Qwen/Qwen2.5-72B-Instruct"
export HF_TOKEN="your_hf_token_here"
export ENV_URL="http://localhost:7860"

# Run inference (with server running in another terminal)
python inference.py
```

### Docker

```bash
docker build -t email-triage-env .
docker run -p 7860:7860 email-triage-env
```

---

## Baseline Scores

Scores obtained with `Qwen/Qwen2.5-72B-Instruct` via Hugging Face Inference API:

| Task   | Score | Steps |
| ------ | ----- | ----- |
| easy   | 1.000 | 5     |
| medium | 0.785 | 10    |
| hard   | 0.753 | 15    |

*(Scores may vary slightly depending on model temperature and API conditions.)*

---

## Project Structure

```
.
├── inference.py           # Baseline inference script (mandatory, root level)
├── openenv.yaml           # OpenEnv metadata
├── pyproject.toml         # Project config
├── requirements.txt       # pip dependencies
├── Dockerfile             # Container for HF Spaces
├── README.md              # This file
├── models.py              # Pydantic models (Action, Observation, State)
├── client.py              # Async HTTP client
└── server/
    ├── __init__.py
    ├── app.py             # FastAPI endpoints
    ├── environment.py     # Core environment logic
    ├── tasks.py           # Task configurations
    ├── graders.py         # Deterministic grading
    └── data.py            # 30 synthetic emails with ground truth
```

## License

MIT
