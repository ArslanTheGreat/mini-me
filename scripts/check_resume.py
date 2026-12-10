"""Check that the resume snapshot is complete and agrees with the feed.

Run from the repo root:

    python3 scripts/check_resume.py

It prints no secret values, only the key names it found.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_KEYS = (
    "ROBLOX_API_KEY",
    "ROBLOX_UNIVERSE_ID",
    "ROBLOX_PLACE_ID",
    "GITHUB_TOKEN",
)
BUILD = ROOT / "projects" / "hidden-gems" / "build" / "Hidden Gems.rbxlx"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
ENV = ROOT / ".env"


def fail(message: str) -> None:
    print("FAIL " + message)


def main() -> int:
    errors = 0

    if not ENV.is_file():
        fail(".env is missing; the clone is not a resume snapshot")
        errors += 1
    else:
        names = {
            line.split("=", 1)[0].strip()
            for line in ENV.read_text(encoding="utf-8").splitlines()
            if "=" in line and not line.lstrip().startswith("#")
        }
        missing = [key for key in REQUIRED_KEYS if key not in names]
        print("ok   .env has %d keys" % len(names))
        if missing:
            fail(".env is missing " + ", ".join(missing))
            errors += 1

    if not BUILD.is_file():
        fail("projects/hidden-gems/build/Hidden Gems.rbxlx is missing")
        errors += 1
    else:
        print("ok   build file is %.1f MB" % (BUILD.stat().st_size / 1_000_000))

    if not FEED.is_file():
        fail("progress.json is missing")
        return 1
    feed = json.loads(FEED.read_text(encoding="utf-8"))
    build_version = feed.get("build_version")
    place_version = feed.get("place_version")
    print("ok   feed build %s, place %s" % (build_version, place_version))
    if build_version != 60:
        fail("feed build_version is %s, expected 60" % build_version)
        errors += 1
    if not isinstance(place_version, int) or place_version < 242:
        fail("feed place_version is %s, expected 242 or later" % place_version)
        errors += 1

    checks = feed.get("checks") or []
    if not any(("place version %d" % place_version) in str(item) for item in checks):
        fail("the feed has no check line for place version %s" % place_version)
        errors += 1
    else:
        print("ok   the feed records the v%d check" % place_version)

    if (ROOT / "RESUME.md").is_file():
        print("ok   RESUME.md is present")
    else:
        fail("RESUME.md is missing")
        errors += 1

    if errors:
        print("resume check: %d problem(s)" % errors)
        return 1
    print("resume check: snapshot looks complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
