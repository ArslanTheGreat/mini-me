"""Executors for gated actions (publish, upload, ...).

In `strict` mode Shield refuses a gated action without an operator token, so there is nothing
to execute. In `autopilot` mode the runner performs the action itself when the reviewed task
reaches the front of the queue, which means every gated action needs a real executor.

Nothing here pretends to succeed: a missing credential, a missing build or an action with no
executor raises, and the runner escalates the task. Every attempt is journaled.

Roblox place publishing (Open Cloud, BETA):

    POST https://apis.roblox.com/universes/v1/{universeId}/places/{placeId}/versions
         ?versionType=Published
    x-api-key: <ROBLOX_API_KEY>
    Content-Type: application/xml (.rbxlx) | application/octet-stream (.rbxl)
    body: the place file bytes
    -> {"versionNumber": 7}

Credentials come from the environment: `ROBLOX_API_KEY`, `ROBLOX_UNIVERSE_ID`,
`ROBLOX_PLACE_ID`. The key needs the `universe-places:write` scope.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable

from . import journal

VERSIONS_URL = (
    "https://apis.roblox.com/universes/v1/{universe}/places/{place}/versions"
    "?versionType=Published"
)
PLACE_SUFFIXES = (".rbxlx", ".rbxl")
CONTENT_TYPES = {".rbxlx": "application/xml", ".rbxl": "application/octet-stream"}
CREDENTIALS = ("ROBLOX_API_KEY", "ROBLOX_UNIVERSE_ID", "ROBLOX_PLACE_ID")


class ActionError(Exception):
    """Base class for action failures."""


class ActionUnavailable(ActionError):
    """A credential, a build, or the executor itself is missing; nothing was sent."""


class ActionUnsupported(ActionError):
    """No executor exists for this gated action."""


class ActionFailed(ActionError):
    """The provider was called and refused the request or could not be reached."""


@dataclass(frozen=True)
class ActionResult:
    action: str
    ok: bool
    detail: str
    simulated: bool = False
    http_status: int | None = None
    version_number: int | None = None
    place_file: str | None = None

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


Opener = Callable[..., Any]


# ------------------------------------------------------------------ place files
#: Filesystem timestamps are coarse on some platforms; a build a moment "before" its own
#: artifact is not stale evidence, while one from an earlier run is minutes or hours older.
STAMP_TOLERANCE = 1.0


def find_place_file(
    artifact: str | Path | None, *, since: float | None = None
) -> Path | None:
    """Locate the built place that belongs to this artifact.

    A worker writes Markdown, not binary, so the build stage drops `*.rbxlx` beside it. Only a
    place at least as new as the artifact it was built from counts: publishing is
    irreversible, and an older build left in the same directory is not this run's evidence.
    Pass `since` to state the cutoff explicitly when the artifact is a directory.
    """
    if not artifact:
        return None
    path = Path(artifact)
    if path.suffix.lower() in PLACE_SUFFIXES and path.is_file():
        return path
    reference = since
    if reference is None and path.is_file():
        reference = path.stat().st_mtime
    if path.is_dir():
        directory = path
    elif path.is_file():
        directory = path.parent
    else:
        # No artifact, no build: never publish a stale place from a guessed directory.
        return None
    if not directory.is_dir():
        return None
    candidates = [
        candidate
        for candidate in directory.rglob("*")
        if candidate.suffix.lower() in PLACE_SUFFIXES and candidate.is_file()
    ]
    if reference is not None:
        cutoff = reference - STAMP_TOLERANCE
        candidates = [c for c in candidates if c.stat().st_mtime >= cutoff]
    if not candidates:
        return None
    return max(candidates, key=lambda candidate: candidate.stat().st_mtime)


# ------------------------------------------------------------------ credentials
def _credentials() -> tuple[str, str, str]:
    values = {name: os.environ.get(name, "").strip() for name in CREDENTIALS}
    missing = [name for name, value in values.items() if not value]
    if missing:
        raise ActionUnavailable(
            f"publishing needs {', '.join(missing)} in the environment "
            f"(see .env.example; the key needs the universe-places:write scope)"
        )
    for name in ("ROBLOX_UNIVERSE_ID", "ROBLOX_PLACE_ID"):
        if not values[name].isdigit():
            raise ActionUnavailable(f"{name} must be a numeric id, got {values[name]!r}")
    return values["ROBLOX_API_KEY"], values["ROBLOX_UNIVERSE_ID"], values["ROBLOX_PLACE_ID"]


# --------------------------------------------------------------------- executors
def _publish(
    action: str,
    place: Path,
    *,
    key: str,
    universe: str,
    place_id: str,
    opener: Opener,
    timeout: int,
) -> ActionResult:
    body = place.read_bytes()
    if not body:
        raise ActionUnavailable(f"place file is empty: {place}")
    content_type = CONTENT_TYPES.get(place.suffix.lower(), "application/octet-stream")
    url = VERSIONS_URL.format(universe=universe, place=place_id)
    request = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "x-api-key": key,
            "Content-Type": content_type,
            "Accept": "application/json",
        },
    )
    try:
        with opener(request, timeout=timeout) as response:
            status = getattr(response, "status", None) or response.getcode()
            text = response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", "replace")[:400]
        except (OSError, AttributeError):
            pass
        hint = ""
        if exc.code == 409 and "server is busy" in detail.lower():
            hint = (
                " — close the place in Studio (or end Team Create) and retry; the lock "
                "can linger about 20 minutes"
            )
        raise ActionFailed(
            f"Open Cloud returned HTTP {exc.code}: {detail or exc.reason}{hint}"
        ) from exc
    except (urllib.error.URLError, OSError) as exc:
        raise ActionFailed(f"Open Cloud request failed: {exc}") from exc

    payload: dict[str, Any] = {}
    try:
        decoded = json.loads(text or "{}")
        if isinstance(decoded, dict):
            payload = decoded
    except json.JSONDecodeError:
        pass
    version = payload.get("versionNumber")
    version_number = int(version) if isinstance(version, (int, str)) and str(version).isdigit() else None
    detail = f"HTTP {status}, version {version_number}" if version_number else f"HTTP {status}"
    return ActionResult(
        action=action,
        ok=True,
        detail=detail,
        http_status=int(status),
        version_number=version_number,
        place_file=str(place),
    )


EXECUTORS = {
    # Both publish the place file to the universe's place; `Saved` drafts are not offered
    # because the operator asked for the game to go live without a sign-off.
    "publish": _publish,
    "upload": _publish,
}


# ------------------------------------------------------------------------ public
def execute(
    action: str,
    artifact: str | Path | None,
    *,
    department: str,
    note: str = "",
    dry_run: bool = False,
    db_path: str | Path | None = None,
    md_path: str | Path | None = None,
    author: str = "overnight",
    opener: Opener | None = None,
) -> ActionResult:
    """Run one gated action. Raises ActionError rather than returning a fake success."""
    executor = EXECUTORS.get(action)
    if executor is None:
        reason = (
            f"no executor for gated action '{action}'; supported: "
            f"{', '.join(sorted(EXECUTORS))}"
        )
        _log("action_unsupported", reason, department, author, {"action": action}, db_path, md_path)
        raise ActionUnsupported(reason)

    place = find_place_file(artifact)
    if dry_run:
        detail = (
            f"would {action} {place.name}" if place else f"would {action}: no built place file yet"
        )
        _log(
            "action_simulated",
            f"{action} dry run: {detail}",
            department,
            author,
            {"action": action, "place_file": str(place) if place else None},
            db_path,
            md_path,
        )
        return ActionResult(
            action=action,
            ok=True,
            detail=detail,
            simulated=True,
            place_file=str(place) if place else None,
        )

    # Credentials first: a missing key is an environment problem the operator fixes once,
    # while a missing build may appear on a later iteration.
    try:
        key, universe, place_id = _credentials()
    except ActionUnavailable as exc:
        _log("action_unavailable", str(exc), department, author, {"action": action}, db_path, md_path)
        raise

    if place is None:
        reason = (
            f"no built place file ({', '.join(PLACE_SUFFIXES)}) next to "
            f"{artifact or 'the task artifact'}; build the place first"
        )
        _log("action_unavailable", reason, department, author, {"action": action}, db_path, md_path)
        raise ActionUnavailable(reason)
    try:
        result = executor(
            action,
            place,
            key=key,
            universe=universe,
            place_id=place_id,
            opener=opener or urllib.request.urlopen,
            timeout=120,
        )
    except ActionError as exc:
        _log(
            "action_failed",
            f"{action} failed: {exc}",
            department,
            author,
            {"action": action, "place_file": str(place), "note": note or None},
            db_path,
            md_path,
        )
        raise
    _log(
        "action_executed",
        f"{action} -> {result.detail} ({Path(result.place_file or '').name})",
        department,
        author,
        {
            "action": action,
            "http_status": result.http_status,
            "version_number": result.version_number,
            "place_file": result.place_file,
            "note": note or None,
        },
        db_path,
        md_path,
    )
    return result


def _log(
    kind: str,
    summary: str,
    department: str,
    author: str,
    payload: dict[str, Any] | None,
    db_path: str | Path | None,
    md_path: str | Path | None,
) -> dict[str, Any]:
    return journal.log_event(
        kind,
        summary,
        actor=author,
        department=department,
        payload=payload,
        db_path=db_path,
        md_path=md_path,
    )
