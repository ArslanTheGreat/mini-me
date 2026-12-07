"""Run one Luau script inside the published Roblox place through Open Cloud.

A Luau Execution task is not a normal server: physics does not run and the place's own
scripts do not start automatically. It still loads the real DataModel, so a task can inspect
the static place, require modules, and run the server entry point itself. That is the only
cloud-side way to see what a published place actually contains without Studio.

    POST https://apis.roblox.com/cloud/v2/universes/{u}/places/{p}/luau-execution-session-tasks
    -> {"path": "...", "state": "QUEUED"}
    GET  https://apis.roblox.com/cloud/v2/{path}
    GET  https://apis.roblox.com/cloud/v2/{path}/logs

The API key needs both Luau Execution scopes:

* ``universe.place.luau-execution-session:write`` to create a task,
* ``universe.place.luau-execution-session:read`` to read its state and logs.

Publishing and Luau Execution are separate permissions. A key that can publish can still be
refused here with ``403 Scope not authorized``; that is a missing permission, not a bad place.
Stdlib only; the caller supplies credentials from the environment.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Callable

API = "https://apis.roblox.com/cloud/v2"
CREDENTIALS = ("ROBLOX_API_KEY", "ROBLOX_UNIVERSE_ID", "ROBLOX_PLACE_ID")
TERMINAL_STATES = frozenset({"COMPLETE", "FAILED", "CANCELLED"})
SCOPE_HINT = (
    "The API key can publish but is not allowed to run Luau. In Creator Dashboard → "
    "Credentials → API Keys → this key → Access Permissions, add the Luau Execution API "
    "scopes universe.place.luau-execution-session:write and "
    "universe.place.luau-execution-session:read, then retry. The key value does not change."
)


class LuauError(Exception):
    """Base class for Luau Execution failures."""


class LuauUnavailable(LuauError):
    """Credentials are missing or malformed; nothing was sent."""


class LuauFailed(LuauError):
    """The provider refused the request, the task failed, or the network broke."""


@dataclass(frozen=True)
class LuauResult:
    state: str
    task: dict[str, Any]
    logs: list[str] = field(default_factory=list)
    logs_error: str | None = None

    @property
    def ok(self) -> bool:
        """Only a completed task with an explicit passing assertion is a pass.

        This client exists for diagnostics. A task that returns no structured assertion (or
        returns one whose failures list is non-empty) must not be treated as a verified boot.
        """
        return self.state == "COMPLETE" and self.asserted_ok is True

    @property
    def results(self) -> list[Any]:
        output = self.task.get("output")
        if not isinstance(output, dict):
            return []
        values = output.get("results")
        return values if isinstance(values, list) else []

    @property
    def assertion(self) -> dict[str, Any] | None:
        """The structured assertion a diagnostic script returned, when it returned one."""
        if self.results and isinstance(self.results[0], dict):
            value = self.results[0]
            if "ok" in value:
                return value
        return None

    @property
    def asserted_ok(self) -> bool | None:
        assertion = self.assertion
        if assertion is None:
            return None
        if self.failures:
            return False
        value = assertion.get("ok")
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.strip().lower() == "true"
        return None

    @property
    def failures(self) -> list[str]:
        assertion = self.assertion
        if assertion is None:
            return []
        values = assertion.get("failures")
        if not isinstance(values, list):
            return []
        return [str(value) for value in values]

    @property
    def failure_detail(self) -> str | None:
        if self.error:
            return self.error
        if self.assertion is None:
            return "the diagnostic returned no structured assertion"
        if self.failures:
            return "; ".join(self.failures)
        if self.asserted_ok is not True:
            return "the diagnostic reported ok=false"
        return None

    @property
    def error(self) -> str | None:
        error = self.task.get("error")
        if not isinstance(error, dict):
            return None
        code = str(error.get("code") or "").strip()
        message = str(error.get("message") or "").strip()
        if code and message:
            return f"{code}: {message}"
        return message or code or None


Opener = Callable[..., Any]
Sleep = Callable[[float], None]


# ------------------------------------------------------------------ credentials
def credentials() -> tuple[str, str, str]:
    values = {name: os.environ.get(name, "").strip() for name in CREDENTIALS}
    missing = [name for name, value in values.items() if not value]
    if missing:
        raise LuauUnavailable(
            f"Luau inspection needs {', '.join(missing)} in the environment "
            f"(see .env.example; {SCOPE_HINT})"
        )
    for name in ("ROBLOX_UNIVERSE_ID", "ROBLOX_PLACE_ID"):
        if not values[name].isdigit():
            raise LuauUnavailable(f"{name} must be a numeric id, got {values[name]!r}")
    return values["ROBLOX_API_KEY"], values["ROBLOX_UNIVERSE_ID"], values["ROBLOX_PLACE_ID"]


# ----------------------------------------------------------------------- wire
def _decode_error(exc: urllib.error.HTTPError) -> str:
    try:
        raw = exc.read().decode("utf-8", "replace")
    except (OSError, AttributeError):
        raw = ""
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        payload = None
    if isinstance(payload, dict):
        errors = payload.get("errors")
        if isinstance(errors, list) and errors:
            messages = []
            for item in errors:
                if isinstance(item, dict) and item.get("message"):
                    messages.append(str(item["message"]))
            if messages:
                raw = "; ".join(messages)
        elif payload.get("message"):
            raw = str(payload["message"])
    return raw.strip()[:600] or str(exc.reason)


def _call(opener: Opener, request: urllib.request.Request, *, timeout: int) -> dict[str, Any]:
    try:
        with opener(request, timeout=timeout) as response:
            text = response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = _decode_error(exc)
        hint = f" — {SCOPE_HINT}" if exc.code in (401, 403) else ""
        raise LuauFailed(f"Open Cloud returned HTTP {exc.code}: {detail}{hint}") from exc
    except (urllib.error.URLError, OSError) as exc:
        raise LuauFailed(f"Open Cloud request failed: {exc}") from exc
    try:
        payload = json.loads(text or "{}")
    except json.JSONDecodeError as exc:
        raise LuauFailed(f"Open Cloud returned non-JSON: {text[:300]!r}") from exc
    if not isinstance(payload, dict):
        raise LuauFailed(f"Open Cloud returned an unexpected payload: {payload!r}")
    return payload


def create_task(
    script: str,
    *,
    universe: str,
    place: str,
    key: str,
    version: str | None = None,
    timeout: int = 120,
    opener: Opener = urllib.request.urlopen,
) -> dict[str, Any]:
    """Create a task for the current place version, or a specific version when given."""
    if not script.strip():
        raise LuauUnavailable("the Luau task script is empty")
    suffix = f"/versions/{version}" if version else ""
    url = (
        f"{API}/universes/{universe}/places/{place}{suffix}"
        "/luau-execution-session-tasks"
    )
    request = urllib.request.Request(
        url,
        data=json.dumps({"script": script, "timeout": f"{int(timeout)}s"}).encode("utf-8"),
        method="POST",
        headers={
            "x-api-key": key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    task = _call(opener, request, timeout=60)
    if not task.get("path"):
        raise LuauFailed(f"Open Cloud did not return a task path: {task!r}")
    return task


def get_task(
    path: str,
    *,
    key: str,
    opener: Opener = urllib.request.urlopen,
    view: str = "BASIC",
) -> dict[str, Any]:
    url = f"{API}/{str(path).lstrip('/')}?view={view}"
    request = urllib.request.Request(
        url, headers={"x-api-key": key, "Accept": "application/json"}
    )
    return _call(opener, request, timeout=60)


def get_logs(
    path: str,
    *,
    key: str,
    opener: Opener = urllib.request.urlopen,
) -> list[str]:
    """Read every retained flat log chunk, following pagination."""
    base = f"{API}/{str(path).lstrip('/')}/logs?view=FLAT&maxPageSize=10000"
    messages: list[str] = []
    token: str | None = None
    for _ in range(20):
        url = base + (f"&pageToken={urllib.parse.quote(token, safe='')}" if token else "")
        request = urllib.request.Request(
            url, headers={"x-api-key": key, "Accept": "application/json"}
        )
        payload = _call(opener, request, timeout=60)
        chunks = payload.get("luauExecutionSessionTaskLogs")
        if isinstance(chunks, list):
            for chunk in chunks:
                if not isinstance(chunk, dict):
                    continue
                values = chunk.get("messages")
                if isinstance(values, list):
                    messages.extend(str(value) for value in values)
        next_token = payload.get("nextPageToken")
        if not isinstance(next_token, str) or not next_token:
            break
        token = next_token
    return messages


# ---------------------------------------------------------------------- public
def run(
    script: str,
    *,
    universe: str | None = None,
    place: str | None = None,
    key: str | None = None,
    version: str | None = None,
    timeout: int = 180,
    poll: float = 2.0,
    opener: Opener = urllib.request.urlopen,
    sleep: Sleep = time.sleep,
) -> LuauResult:
    """Create a task, wait for a terminal state, and return its results and logs."""
    if not (universe and place and key):
        env_key, env_universe, env_place = credentials()
        key = key or env_key
        universe = universe or env_universe
        place = place or env_place
    assert key and universe and place

    created = create_task(
        script,
        universe=universe,
        place=place,
        key=key,
        version=version,
        timeout=timeout,
        opener=opener,
    )
    path = str(created["path"])
    deadline = time.monotonic() + timeout + 15
    task = created
    while str(task.get("state") or "").upper() not in TERMINAL_STATES:
        if time.monotonic() > deadline:
            raise LuauFailed(
                f"Luau task {path} did not finish within {timeout + 15}s "
                f"(last state {task.get('state')!r})"
            )
        sleep(poll)
        task = get_task(path, key=key, opener=opener)

    state = str(task.get("state") or "STATE_UNSPECIFIED").upper()
    logs: list[str] = []
    logs_error: str | None = None
    try:
        logs = get_logs(path, key=key, opener=opener)
    except LuauError as exc:
        # A failed task can still be reported without its logs, but say why they are missing.
        if state == "COMPLETE":
            raise
        logs_error = str(exc)
    return LuauResult(state=state, task=task, logs=logs, logs_error=logs_error)


def describe(result: LuauResult) -> str:
    """A compact report for a terminal task, never inventing a passing state."""
    lines = [f"state: {result.state}"]
    if result.assertion is None:
        lines.append("assertion: MISSING")
    else:
        lines.append("assertion: " + ("ok" if result.asserted_ok else "FAILED"))
        for failure in result.failures:
            lines.append(f"  failed: {failure}")
    if result.error:
        lines.append(f"error: {result.error}")
    for value in result.results:
        if isinstance(value, str):
            lines.append(value)
        else:
            lines.append(json.dumps(value, ensure_ascii=False))
    if result.logs_error:
        lines.append(f"logs unavailable: {result.logs_error}")
    if result.logs:
        lines.append("logs:")
        lines.extend(f"  {line}" for line in result.logs)
    return "\n".join(lines)

