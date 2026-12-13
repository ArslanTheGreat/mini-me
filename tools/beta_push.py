#!/usr/bin/env python3
"""Push repo Luau files into the open BETA place.

Pass 161: the hand-written list of 19 files is gone. This is now a thin wrapper over `tools/deploy.py`, which walks
`projects/hidden-gems-beta/src` and maps each folder to its place folder:

    shared -> ReplicatedStorage.Shared
    server -> ServerScriptService.BetaServer
    client -> StarterPlayer.StarterPlayerScripts.BetaClient

Why: the list left 95 of the 114 files in `src/` running whatever old copy the place was saved with - the floating
card, the paint, the doors, the air, the crowns - and no part count ever dropped, so every save looked clean.

    python3 tools/beta_push.py                # every .luau file under src/
    python3 tools/beta_push.py RusticShapes   # only the files whose path holds this text
    python3 tools/deploy.py check             # hash every file against the place, and refuse a save on any row
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import deploy  # noqa: E402
from deploy import luau, push_one, repo_files  # noqa: E402,F401


def push(place_path: str, source: str, datamodel: str = "Edit") -> str:
    """One file into one place path, for a caller that already knows both."""
    return push_one(place_path, source, datamodel)


def main() -> int:
    names = sys.argv[1:]
    files = repo_files()
    print(f"deploy: {len(files)} .luau files under {deploy.SRC.relative_to(ROOT)}")
    if names:
        files = [row for row in files if any(name in row[0].as_posix() for name in names)]
        print(f"deploy: {len(files)} of them match {names}")
    pushed, failed = 0, []
    for path, place_path in files:
        answer = push_one(place_path, path.read_text(encoding="utf-8"))
        if answer.startswith("OK"):
            pushed += 1
        else:
            failed.append(f"{place_path}: {answer}")
            print(answer)
    print(f"pushed {pushed} of {len(files)}")
    if failed:
        print("stopped - no script to land in: " + "; ".join(failed))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
