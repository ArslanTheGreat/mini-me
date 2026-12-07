"""Load the project's gitignored `.env` into the environment (stdlib only).

Every CLI reads credentials from ``os.environ`` and the README points operators at a
gitignored `.env`, so this is the one place that file is read. Exported values always win:
a key already present in the environment is never overwritten, which keeps `DISCORD_BOT_TOKEN=... python3 ...`
and CI jobs authoritative over a stale local file. A missing or unreadable file is not an
error — the system runs with fewer capabilities instead of failing to start.

    from lib import env
    env.load()

The loader is called from each script's ``__main__`` block, not at import time, so tests
and modules that import these scripts never pick up a developer's real credentials.
"""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PATH = ROOT / ".env"


def parse(text: str) -> dict[str, str]:
    """Parse `KEY=value` lines, skipping blanks, comments and unparseable lines."""
    values: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].lstrip()
        key, sep, value = line.partition("=")
        key = key.strip()
        if not sep or not key:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        values[key] = value
    return values


def load(path: str | Path | None = None, *, override: bool = False) -> dict[str, str]:
    """Apply the file's values and return the ones that were set.

    With ``override`` false (the default) an empty or already-set environment variable keeps
    the process's value, so the shell and CI always take precedence over the file.
    """
    target = Path(path) if path is not None else DEFAULT_PATH
    try:
        text = target.read_text(encoding="utf-8")
    except OSError:
        return {}
    applied: dict[str, str] = {}
    for key, value in parse(text).items():
        if not override and os.environ.get(key, "").strip():
            continue
        os.environ[key] = value
        applied[key] = value
    return applied
