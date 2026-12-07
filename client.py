"""
Thin async HTTP client for the Email Triage environment.

Supports two modes:
  1. Direct connection:      EmailTriageEnv(base_url="http://localhost:7860")
  2. Docker container mode:  await EmailTriageEnv.from_docker_image("image:tag")
"""

from __future__ import annotations

import asyncio
import subprocess
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import httpx

from models import EmailTriageAction, EmailTriageObservation


@dataclass
class ClientStepResult:
    observation: EmailTriageObservation
    reward: float = 0.0
    done: bool = False
    info: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ClientResetResult:
    observation: EmailTriageObservation
    reward: Optional[float] = None
    done: bool = False


class EmailTriageEnv:
    """Async client that talks to the EmailTriageEnv FastAPI server."""

    def __init__(self, base_url: str = "http://localhost:7860"):
        self.base_url = base_url.rstrip("/")
        self._client = httpx.AsyncClient(base_url=self.base_url, timeout=60.0)
        self._container_id: Optional[str] = None
        self.session_id: Optional[str] = None

    # ── Factory: Docker image ─────────────────────────────────────────
    @classmethod
    async def from_docker_image(
        cls,
        image_name: str,
        port: int = 7860,
        startup_timeout: int = 120,
    ) -> "EmailTriageEnv":
        container_id = (
            subprocess.check_output(
                ["docker", "run", "-d", "-p", f"{port}:7860", image_name],
                stderr=subprocess.STDOUT,
            )
            .decode()
            .strip()
        )

        deadline = time.time() + startup_timeout
        while time.time() < deadline:
            try:
                resp = httpx.get(f"http://localhost:{port}/", timeout=3.0)
                if resp.status_code == 200:
                    break
            except (httpx.ConnectError, httpx.ReadTimeout):
                pass
            await asyncio.sleep(1)
        else:
            subprocess.run(["docker", "stop", container_id], capture_output=True)
            subprocess.run(["docker", "rm", container_id], capture_output=True)
            raise TimeoutError(
                f"Container from {image_name} did not become healthy in {startup_timeout}s"
            )

        instance = cls(base_url=f"http://localhost:{port}")
        instance._container_id = container_id
        return instance

    # ── Core API ──────────────────────────────────────────────────────
    async def reset(self, task_id: str = "easy", mode: str = "eval") -> ClientResetResult:
        resp = await self._client.post(
            "/reset",
            params={"task_id": task_id, "mode": mode},
            headers=self._session_headers(),
        )
        resp.raise_for_status()
        data = resp.json()
        self.session_id = data.get("session_id") or resp.headers.get("x-session-id")
        obs = EmailTriageObservation(**data["observation"])
        return ClientResetResult(
            observation=obs,
            reward=data.get("reward"),
            done=data.get("done", False),
        )

    def _session_headers(self) -> Dict[str, str]:
        if not self.session_id:
            return {}
        return {"X-Session-Id": self.session_id}

    async def step(self, action: EmailTriageAction) -> ClientStepResult:
        resp = await self._client.post(
            "/step",
            json=action.model_dump(mode="json"),
            headers=self._session_headers(),
        )
        resp.raise_for_status()
        data = resp.json()
        obs = EmailTriageObservation(**data["observation"])
        return ClientStepResult(
            observation=obs,
            reward=data.get("reward", 0.0),
            done=data.get("done", False),
            info=data.get("info", {}),
        )

    async def get_state(self) -> Dict[str, Any]:
        resp = await self._client.get("/state", headers=self._session_headers())
        resp.raise_for_status()
        return resp.json()

    async def get_tasks(self) -> Dict[str, Any]:
        resp = await self._client.get("/tasks")
        resp.raise_for_status()
        return resp.json()

    async def get_score(self) -> float:
        resp = await self._client.get("/grader", headers=self._session_headers())
        resp.raise_for_status()
        return resp.json().get("score", 0.0)

    # ── Lifecycle ─────────────────────────────────────────────────────
    async def close(self):
        await self._client.aclose()
        if self._container_id:
            subprocess.run(
                ["docker", "stop", self._container_id], capture_output=True
            )
            subprocess.run(
                ["docker", "rm", self._container_id], capture_output=True
            )
            self._container_id = None

    async def __aenter__(self) -> "EmailTriageEnv":
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.close()
