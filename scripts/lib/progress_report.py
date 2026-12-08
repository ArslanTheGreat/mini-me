"""The progress report the Discord bot serves and announces.

The feed is deliberately small and editable: ``projects/hidden-gems/progress.json`` carries
the human-written feature/nature notes, while the build and place versions are checked
against the project and the append-only journal at read time. The feed may describe a build
ahead of a slow publish, so the report takes the newer of the feed's place version and the
newest matching successful publish; a lagging ledger never downgrades it.

This module has no network code. ``scripts/discord.py progress`` renders or posts it and
``scripts/lib/discord_commands.py`` serves it to people who ask the bot.
"""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PATH = ROOT / "projects" / "hidden-gems" / "progress.json"
DEFAULT_DB = ROOT / "journal" / "ledger.db"
DEFAULT_README = ROOT / "projects" / "hidden-gems" / "README.md"
DEFAULT_BOOT = ROOT / "projects" / "hidden-gems" / "src" / "server" / "Boot.luau"
FOCUSES = ("progress", "features", "nature")


class ProgressError(Exception):
    """The progress feed is missing or malformed; nothing should be posted."""


@dataclass(frozen=True)
class Entry:
    title: str
    detail: str


@dataclass(frozen=True)
class Progress:
    project: str
    tagline: str
    build_version: int
    place_version: int
    updated: str
    features: tuple[Entry, ...]
    nature: tuple[Entry, ...]
    checks: tuple[str, ...]
    not_proven: tuple[str, ...]
    experience_url: str = ""
    published_at: str = ""
    readme_hash: str = ""
    signature: str = ""

    def as_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["features"] = [asdict(entry) for entry in self.features]
        data["nature"] = [asdict(entry) for entry in self.nature]
        return data


def _text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def _entry(raw: Any, *, where: str) -> Entry:
    if not isinstance(raw, dict):
        raise ProgressError(f"{where} entries must be objects with title and detail")
    title = str(raw.get("title") or "").strip()
    detail = str(raw.get("detail") or "").strip()
    if not title or not detail:
        raise ProgressError(f"{where} entry needs a non-empty title and detail")
    return Entry(title=title, detail=detail)


def _entries(raw: Any, *, where: str) -> tuple[Entry, ...]:
    if not isinstance(raw, list) or not raw:
        raise ProgressError(f"{where} must be a non-empty list")
    return tuple(_entry(item, where=where) for item in raw)


def _strings(raw: Any, *, where: str) -> tuple[str, ...]:
    if raw is None:
        return ()
    if not isinstance(raw, list) or any(not isinstance(item, str) or not item.strip() for item in raw):
        raise ProgressError(f"{where} must be a list of non-empty strings")
    return tuple(item.strip() for item in raw)


def _build_version(path: Path, fallback: int) -> int:
    match = re.search(r"BUILD_VERSION\s*=\s*(\d+)", _text(path))
    return int(match.group(1)) if match else fallback


def _latest_publish(db_path: Path, project: str = "") -> tuple[int | None, str]:
    """Return the newest successful publish version and timestamp from the ledger.

    Missing, locked or old ledgers are normal: the report falls back to the feed's place
    version rather than failing. Only a successful ``action_executed`` row counts, and when
    the row names a place file it must belong to this project; the ledger is shared by every
    department, so a different game's publish must not become Hidden Gems' place number.
    """
    if not db_path.is_file():
        return None, ""
    try:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=2)
        try:
            rows = conn.execute(
                "SELECT ts, payload FROM events WHERE kind = 'action_executed' "
                "ORDER BY id DESC LIMIT 50"
            ).fetchall()
        finally:
            conn.close()
    except sqlite3.Error:
        return None, ""
    for ts, payload in rows:
        try:
            data = json.loads(payload or "{}")
        except (TypeError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict) or data.get("action") not in ("publish", "upload"):
            continue
        place_file = str(data.get("place_file") or "").strip()
        if project and place_file:
            stem = Path(place_file).stem.lower().replace("-", " ").replace("_", " ")
            if project.lower().replace("-", " ").replace("_", " ") not in stem:
                continue
        version = data.get("version_number")
        if isinstance(version, bool):
            continue
        if isinstance(version, int) or (isinstance(version, str) and version.isdigit()):
            return int(version), str(ts or "")
    return None, ""


def load(
    path: str | Path | None = None,
    *,
    db_path: str | Path | None = None,
    readme_path: str | Path | None = None,
    boot_path: str | Path | None = None,
) -> Progress:
    """Read and validate the feed, then reconcile its versions with the code and ledger."""
    feed_path = Path(path) if path else DEFAULT_PATH
    try:
        feed_bytes = feed_path.read_bytes()
    except OSError as exc:
        raise ProgressError(f"cannot read progress feed {feed_path}: {exc}") from exc
    try:
        raw = json.loads(feed_bytes)
    except json.JSONDecodeError as exc:
        raise ProgressError(f"progress feed {feed_path} is not valid JSON: {exc}") from exc
    if not isinstance(raw, dict):
        raise ProgressError("progress feed must be a JSON object")

    project = str(raw.get("project") or "").strip()
    if not project:
        raise ProgressError("progress feed needs a project name")
    tagline = str(raw.get("tagline") or "").strip()
    try:
        feed_build = int(raw.get("build_version") or 0)
        feed_place = int(raw.get("place_version") or 0)
    except (TypeError, ValueError) as exc:
        raise ProgressError("build_version and place_version must be integers") from exc
    if feed_build <= 0 or feed_place <= 0:
        raise ProgressError("build_version and place_version must be positive")

    build_version = _build_version(
        Path(boot_path) if boot_path else DEFAULT_BOOT, feed_build
    )
    published_version, published_at = _latest_publish(
        Path(db_path) if db_path else DEFAULT_DB, project
    )
    # A feed may describe the current build ahead of a slow publish, and the ledger may
    # know about a newer publish the feed has not caught up with. Report the newer truth.
    place_version = max(feed_place, published_version or 0)
    updated = str(raw.get("updated") or "").strip()
    if published_at and published_at > updated:
        updated = published_at
    if not updated:
        updated = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    features = _entries(raw.get("features"), where="features")
    nature = _entries(raw.get("nature"), where="nature")
    checks = _strings(raw.get("checks"), where="checks")
    not_proven = _strings(raw.get("not_proven"), where="not_proven")
    experience_url = str(raw.get("experience_url") or "").strip()

    readme = Path(readme_path) if readme_path else DEFAULT_README
    readme_text = _text(readme)
    readme_hash = hashlib.sha256(readme_text.encode("utf-8")).hexdigest()
    signature = hashlib.sha256(
        b"\x1f".join(
            [
                feed_bytes,
                str(build_version).encode(),
                str(place_version).encode(),
                updated.encode(),
                readme_text.encode(),
            ]
        )
    ).hexdigest()

    return Progress(
        project=project,
        tagline=tagline,
        build_version=build_version,
        place_version=place_version,
        updated=updated,
        features=features,
        nature=nature,
        checks=checks,
        not_proven=not_proven,
        experience_url=experience_url,
        published_at=published_at,
        readme_hash=readme_hash,
        signature=signature,
    )


def _date(stamp: str) -> str:
    return stamp[:10] if len(stamp) >= 10 else "unknown"


def _bullets(entries: tuple[Entry, ...]) -> list[str]:
    return [f"- **{entry.title}** — {entry.detail}" for entry in entries]


def _checks(checks: tuple[str, ...]) -> list[str]:
    return [f"- {item}" for item in checks]


def render(progress: Progress, focus: str = "progress") -> str:
    """Render a Discord-ready report. ``focus`` is progress, features or nature."""
    focus = (focus or "progress").lower()
    if focus not in FOCUSES:
        raise ProgressError(f"unknown progress focus '{focus}'; choose {', '.join(FOCUSES)}")

    title = {
        "progress": "progress report",
        "features": "new features",
        "nature": "nature watch",
    }[focus]
    lines = [
        f"🌿 **{progress.project} — {title}**",
        f"Build **{progress.build_version}** · place **{progress.place_version}** · "
        f"updated **{_date(progress.updated)}**",
        "",
    ]
    if progress.tagline:
        lines += [progress.tagline, ""]

    if focus in ("progress", "features"):
        lines += ["**What is new**", *_bullets(progress.features), ""]
    if focus in ("progress", "nature"):
        lines += ["**Nature watch**", *_bullets(progress.nature), ""]
    if focus in ("progress", "features") and progress.checks:
        lines += ["**Checks**", *_checks(progress.checks), ""]
    if focus == "progress" and progress.not_proven:
        lines += ["**Not proven**", *_checks(progress.not_proven), ""]
    if progress.experience_url:
        lines += [f"Play: {progress.experience_url}", ""]
    lines += [
        "Mention the bot with `progress`, `features` or `nature`; prefix commands "
        "(`!progress`, `!features`, `!nature`) also work when Message Content is enabled.",
    ]
    return "\n".join(lines).strip()


def snapshot(progress: Progress) -> dict[str, Any]:
    """The small feed state the listener keeps between polls for change-aware notices."""
    return {
        "features": [asdict(entry) for entry in progress.features],
        "nature": [asdict(entry) for entry in progress.nature],
        "checks": list(progress.checks),
        "not_proven": list(progress.not_proven),
        "build_version": progress.build_version,
        "place_version": progress.place_version,
        "updated": progress.updated,
        "readme_hash": progress.readme_hash,
    }


def _changed(
    entries: tuple[Entry, ...], previous: Any
) -> list[Entry]:
    if not isinstance(previous, list):
        return []
    old: dict[str, str] = {}
    for item in previous:
        if isinstance(item, dict) and item.get("title"):
            old[str(item["title"])] = str(item.get("detail") or "")
    return [
        entry
        for entry in entries
        if old.get(entry.title) != entry.detail
    ]


def _removed(entries: tuple[Entry, ...], previous: Any) -> list[str]:
    if not isinstance(previous, list):
        return []
    current = {entry.title for entry in entries}
    return [
        str(item["title"])
        for item in previous
        if isinstance(item, dict) and item.get("title") and str(item["title"]) not in current
    ]


def should_announce(progress: Progress, previous: dict[str, Any] | None = None) -> bool:
    """Whether a feed change deserves a Discord post.

    Test-count/check-only changes are useful in the feed but are not new functionality or
    nature; the listener records them without filling the channel. A build, place, README,
    feature, nature or removal change is worth a short post.
    """
    if not isinstance(previous, dict):
        return True
    return bool(
        _changed(progress.features, previous.get("features"))
        or _changed(progress.nature, previous.get("nature"))
        or _removed(progress.features, previous.get("features"))
        or _removed(progress.nature, previous.get("nature"))
        or (
            previous.get("readme_hash")
            and previous.get("readme_hash") != progress.readme_hash
        )
        or previous.get("build_version") != progress.build_version
        or previous.get("place_version") != progress.place_version
    )


def digest(progress: Progress, previous: dict[str, Any] | None = None) -> str:
    """A short notice for the watcher that names only what actually changed.

    ``previous`` is the listener's saved feed snapshot. With a snapshot, a checks-only or
    build/place-only edit gets a neutral metadata notice and never borrows the first feature
    as if it were new. Without one (a first post) the leading feature and nature entry are
    the sensible introduction.
    """
    old = previous if isinstance(previous, dict) else None
    changed_features = _changed(progress.features, (old or {}).get("features"))
    changed_nature = _changed(progress.nature, (old or {}).get("nature"))
    removed = _removed(progress.features, (old or {}).get("features")) + _removed(
        progress.nature, (old or {}).get("nature")
    )
    shown_features = changed_features if old else [progress.features[0]]
    shown_nature = changed_nature if old else [progress.nature[0]]
    notes_changed = bool(
        old
        and old.get("readme_hash")
        and old.get("readme_hash") != progress.readme_hash
    )
    build_changed = bool(old and old.get("build_version") != progress.build_version)
    place_changed = bool(old and old.get("place_version") != progress.place_version)
    checks_changed = bool(old and old.get("checks") != list(progress.checks))
    updated_changed = bool(old and old.get("updated") and old.get("updated") != progress.updated)

    lines = [
        f"🌿 **{progress.project} — progress updated**",
        f"Build **{progress.build_version}** · place **{progress.place_version}**",
    ]
    if shown_features:
        lines.append("**Features**")
        lines += [f"- **{entry.title}** — {entry.detail}" for entry in shown_features[:2]]
    if shown_nature:
        lines.append("**Nature**")
        lines += [f"- **{entry.title}** — {entry.detail}" for entry in shown_nature[:2]]
    if removed:
        lines.append("**Removed**")
        lines += [f"- {title}" for title in removed[:3]]
    if notes_changed:
        lines.append("**Project notes updated** — the README changed.")
    if build_changed or place_changed:
        claims = []
        if build_changed:
            claims.append(f"Build **{progress.build_version}**")
        if place_changed:
            claims.append(f"place **{progress.place_version}**")
        lines.append("**Build/place updated** — " + " · ".join(claims) + ".")
    if checks_changed:
        lines.append("**Checks updated** — verification notes changed.")
    if updated_changed and not (build_changed or place_changed or checks_changed):
        lines.append(f"**Progress refreshed** — updated {progress.updated}.")
    if old and not any(
        [shown_features, shown_nature, removed, notes_changed, build_changed,
         place_changed, checks_changed, updated_changed]
    ):
        lines.append("**Progress feed refreshed** — no feature text changed.")
    lines += [
        "",
        "Mention the bot with `progress` or `nature`; prefix commands (`!progress`, "
        "`!features`, `!nature`) also work when Message Content is enabled.",
    ]
    return "\n".join(lines)
