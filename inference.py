"""
Inference Script — Email Triage Environment
============================================
MANDATORY
- Environment variables:
    API_BASE_URL   The API endpoint for the LLM.
    MODEL_NAME     The model identifier to use for inference.
    HF_TOKEN       Your Hugging Face / API key.
    LOCAL_IMAGE_NAME  (optional) Docker image name for containerised execution.
    ENV_URL           (optional) Direct URL to a running server (default: http://localhost:7860).

STDOUT FORMAT
    [START] task=<task_name> env=<benchmark> model=<model_name>
    [STEP]  step=<n> action=<action_str> reward=<0.00> done=<true|false> error=<msg|null>
    [END]   success=<true|false> steps=<n> score=<s> rewards=<r1,r2,...,rn>
"""

import asyncio
import json
import os
import textwrap
from typing import List, Optional

from openai import OpenAI

from client import EmailTriageEnv
from models import EmailTriageAction

# ── Configuration ─────────────────────────────────────────────────────
API_BASE_URL = os.getenv("API_BASE_URL", "https://router.huggingface.co/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-72B-Instruct")
HF_TOKEN = os.getenv("HF_TOKEN")
LOCAL_IMAGE_NAME = os.getenv("LOCAL_IMAGE_NAME")
ENV_URL = os.getenv("ENV_URL", "http://localhost:7860")
BENCHMARK = "email_triage"
TASK_IDS = ["easy", "medium", "hard"]
MAX_RETRIES = 2
TEMPERATURE = 0.3
MAX_TOKENS = 600
LLM_TIMEOUT = 30.0

SYSTEM_PROMPT = textwrap.dedent("""\
You are a customer support email triage agent. For each email you receive,
you must analyse it and output a JSON object with these fields:

{
    "category": one of "billing", "technical", "general", "complaint", "feature_request",
    "priority": one of "low", "medium", "high", "urgent",
    "department": one of "billing_dept", "tech_support", "general_support", "escalation_team", "product_team",
    "response": "A professional, empathetic response addressing the customer's concerns."
}

Guidelines:
- billing: invoices, charges, refunds, subscriptions, pricing errors
- technical: bugs, outages, setup issues, integrations, data loss, security
- general: product info, pricing inquiries, how-to questions
- complaint: dissatisfaction, poor experience, escalation demands, legal threats
- feature_request: new capabilities, improvements, enhancements

Priority rules:
- urgent: security incidents, total outages, legal/compliance deadlines, data loss
- high: blocking issues, financial errors, enterprise customers with SLA
- medium: non-blocking bugs, standard requests needing attention
- low: informational, feature requests, minor questions

Department routing:
- billing_dept: all billing/payment/invoice/refund issues
- tech_support: bugs, technical setup, integrations, data issues
- general_support: general inquiries, pricing questions, product info
- escalation_team: complaints, security incidents, SLA breaches, legal concerns
- product_team: feature requests, improvement suggestions

For the response field: write a professional, empathetic reply that acknowledges the
customer's concern, explains next steps, and offers help. Always be respectful.

Output ONLY the JSON object, no markdown fences, no extra text.
""")


# ── Structured logging ────────────────────────────────────────────────
def log_start(task: str, env: str, model: str) -> None:
    print(f"[START] task={task} env={env} model={model}", flush=True)


def log_step(
    step: int, action: str, reward: float, done: bool, error: Optional[str]
) -> None:
    err = error if error else "null"
    print(
        f"[STEP] step={step} action={action} reward={reward:.2f} "
        f"done={str(done).lower()} error={err}",
        flush=True,
    )


def log_end(
    success: bool, steps: int, score: float, rewards: List[float]
) -> None:
    rewards_str = ",".join(f"{r:.2f}" for r in rewards)
    print(
        f"[END] success={str(success).lower()} steps={steps} "
        f"score={score:.3f} rewards={rewards_str}",
        flush=True,
    )


# ── LLM interaction ──────────────────────────────────────────────────
def build_user_prompt(obs: dict, task_id: str) -> str:
    lines = [
        f"Task: {task_id}",
        f"Email ID: {obs['email_id']}",
        f"From: {obs['sender']}",
        f"Date: {obs['timestamp']}",
        f"Subject: {obs['subject']}",
        "",
        obs["body"],
    ]
    if obs.get("require_response"):
        lines.append("\nIMPORTANT: You MUST include a 'response' field with a drafted customer reply.")
    else:
        lines.append("\nNote: A drafted response is optional but may improve your score.")
    if obs.get("feedback"):
        lines.append(f"\nFeedback from previous action: {obs['feedback']}")
    return "\n".join(lines)


def parse_llm_output(text: str, email_id: str) -> EmailTriageAction:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[-1]
        if cleaned.endswith("```"):
            cleaned = cleaned[: cleaned.rfind("```")]
        cleaned = cleaned.strip()

    data = json.loads(cleaned)
    return EmailTriageAction(
        email_id=email_id,
        category=data.get("category", "general"),
        priority=data.get("priority", "medium"),
        department=data.get("department", "general_support"),
        response=data.get("response"),
    )


def get_model_action(
    client: OpenAI, obs: dict, task_id: str
) -> EmailTriageAction:
    prompt = build_user_prompt(obs, task_id)
    for attempt in range(MAX_RETRIES + 1):
        try:
            completion = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS,
                stream=False,
                timeout=LLM_TIMEOUT,
            )
            text = (completion.choices[0].message.content or "").strip()
            return parse_llm_output(text, obs["email_id"])
        except json.JSONDecodeError:
            if attempt == MAX_RETRIES:
                return _fallback_action(obs["email_id"])
            continue
        except Exception:
            if attempt == MAX_RETRIES:
                return _fallback_action(obs["email_id"])
    return _fallback_action(obs["email_id"])


def _fallback_action(email_id: str) -> EmailTriageAction:
    return EmailTriageAction(
        email_id=email_id,
        category="general",
        priority="medium",
        department="general_support",
        response="Thank you for reaching out. We have received your message and a team member will review it shortly.",
    )


def format_action_str(action: EmailTriageAction) -> str:
    base = (
        f"triage(id='{action.email_id}',"
        f"cat='{action.category}',"
        f"pri='{action.priority}',"
        f"dept='{action.department}')"
    )
    return base


# ── Main loop ─────────────────────────────────────────────────────────
async def run_task(
    env: EmailTriageEnv, llm: OpenAI, task_id: str
) -> dict:
    log_start(task=task_id, env=BENCHMARK, model=MODEL_NAME)

    rewards: List[float] = []
    steps_taken = 0
    score = 0.0
    success = False

    try:
        result = await env.reset(task_id=task_id)
        obs = result.observation

        while not obs.done:
            obs_dict = obs.model_dump()
            action = get_model_action(llm, obs_dict, task_id)
            result = await env.step(action)

            obs = result.observation
            reward = result.reward
            done = result.done
            steps_taken += 1

            rewards.append(reward)
            log_step(
                step=steps_taken,
                action=format_action_str(action),
                reward=reward,
                done=done,
                error=None,
            )

            if done:
                break

        score = await env.get_score()
        success = score >= 0.1

    except Exception as exc:
        log_step(
            step=steps_taken + 1,
            action="error",
            reward=0.0,
            done=True,
            error=str(exc),
        )
    finally:
        log_end(success=success, steps=steps_taken, score=score, rewards=rewards)

    return {"task_id": task_id, "score": score, "steps": steps_taken, "success": success}


def _make_openai_client() -> OpenAI:
    """Create OpenAI client with robust httpx transport settings."""
    import httpx as _httpx

    transport = _httpx.HTTPTransport(retries=2)
    http_client = _httpx.Client(
        transport=transport,
        timeout=_httpx.Timeout(LLM_TIMEOUT, connect=15.0),
    )
    return OpenAI(
        base_url=API_BASE_URL,
        api_key=HF_TOKEN,
        http_client=http_client,
        max_retries=2,
    )


async def main() -> None:
    llm = _make_openai_client()

    if LOCAL_IMAGE_NAME:
        env = await EmailTriageEnv.from_docker_image(LOCAL_IMAGE_NAME)
    else:
        env = EmailTriageEnv(base_url=ENV_URL)

    results = []
    try:
        for task_id in TASK_IDS:
            result = await run_task(env, llm, task_id)
            results.append(result)
    finally:
        await env.close()

    print("\n=== Baseline Results ===", flush=True)
    for r in results:
        status = "PASS" if r["success"] else "FAIL"
        print(
            f"  {r['task_id']:6s} | score={r['score']:.3f} | "
            f"steps={r['steps']} | {status}",
            flush=True,
        )


if __name__ == "__main__":
    asyncio.run(main())
