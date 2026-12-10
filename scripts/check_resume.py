"""Check that the resume snapshot is complete and agrees with the feed.

Run from the repo root:

    python3 scripts/check_resume.py

It prints no secret values, only the key names it found. The expected build
number comes from Configs.luau, and the live place version comes from the feed;
RESUME.md must name the same live version, so a stale handoff fails here.
"""

from __future__ import annotations

import json
import re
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
CONFIGS = ROOT / "projects" / "hidden-gems" / "src" / "shared" / "Configs.luau"
RESUME = ROOT / "RESUME.md"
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

    config_match = re.search(r"buildVersion\s*=\s*(\d+)", CONFIGS.read_text(encoding="utf-8")) if CONFIGS.is_file() else None
    if not config_match:
        fail("Configs.luau has no buildVersion")
        return 1
    expected_build = int(config_match.group(1))

    if not FEED.is_file():
        fail("progress.json is missing")
        return 1
    feed = json.loads(FEED.read_text(encoding="utf-8"))
    build_version = feed.get("build_version")
    place_version = feed.get("place_version")
    print("ok   Configs build %d, feed build %s, place %s" % (expected_build, build_version, place_version))
    if build_version != expected_build:
        fail("feed build_version is %s, Configs says %d" % (build_version, expected_build))
        errors += 1
    if not isinstance(place_version, int):
        fail("feed place_version is not a number")
        return 1
    if not (FEED.parent / "build" / "Hidden Gems.rbxlx").is_file():
        fail("the feed has no build file next to it")
        errors += 1

    checks = feed.get("checks") or []
    if not any(("place version %d" % place_version) in str(item) for item in checks):
        fail("the feed has no check line for place version %s" % place_version)
        errors += 1
    else:
        print("ok   the feed records the v%d check" % place_version)

    if not RESUME.is_file():
        fail("RESUME.md is missing")
        errors += 1
    else:
        resume_text = RESUME.read_text(encoding="utf-8")
        live = re.search(r"Live place is version \*\*(\d+)\*\*", resume_text)
        if not live:
            fail("RESUME.md has no live place version line")
            errors += 1
        elif int(live.group(1)) != place_version:
            fail("RESUME.md says live version %s, the feed says %s" % (live.group(1), place_version))
            errors += 1
        else:
            print("ok   RESUME.md names live version %d" % place_version)
        stale = re.findall(r"not baked in v(\d+)", resume_text)
        if stale and stale[0] != str(place_version):
            fail("RESUME.md names v%s as the current preview version" % stale[0])
            errors += 1

    if errors:
        print("resume check: %d problem(s)" % errors)
        return 1
    print("resume check: snapshot looks complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
