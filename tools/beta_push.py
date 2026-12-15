#!/usr/bin/env python3
"""Push only the named changed repo Luau files into the open BETA place.

Pass 161: the hand-written list of 19 files is gone. This is now a thin wrapper over `tools/deploy.py`, which walks
`projects/hidden-gems-beta/src` and maps each folder to its place folder:

    shared -> ReplicatedStorage.Shared
    server -> ServerScriptService.BetaServer
    client -> StarterPlayer.StarterPlayerScripts.BetaClient

Why: the list left 95 of the 114 files in `src/` running whatever old copy the place was saved with - the floating
card, the paint, the doors, the air, the crowns - and no part count ever dropped, so every save looked clean.

A whole-`src` push would now write old repo copies over newer place work (for example Boofy's v650 HUD repair).
So the changed list is required, by exact name; an empty list or an unknown name is refused. See
`docs/SAVE-SAFETY.md`.

    python3 tools/beta_push.py shared/HudLayout.luau   # only the named changed file(s)
    python3 tools/beta_push.py RusticShapes            # refused: a substring is not an exact name
    python3 tools/deploy.py check                      # hash every file against the place, and refuse a save on any row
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
    if "--allow-non-beta" in names:
        names = [name for name in names if name != "--allow-non-beta"]
        deploy.allow_non_beta("--allow-non-beta on beta_push")
    if not deploy.assert_cloud_place():
        return 2
    files = repo_files()
    print(f"deploy: {len(files)} .luau files under {deploy.SRC.relative_to(ROOT)}")
    try:
        chosen = deploy.select_changed(files, names)
    except deploy.DeployError as error:
        print(f"refused: {error}")
        return 2
    print("deploy: pushing %d named file(s): %s" % (
        len(chosen), ", ".join(path.relative_to(ROOT).as_posix() for path, _place in chosen)))
    pushed, failed = 0, []
    for path, place_path in chosen:
        answer = push_one(place_path, path.read_text(encoding="utf-8"))
        if answer.startswith("OK"):
            pushed += 1
        else:
            failed.append(f"{place_path}: {answer}")
            print(answer)
    print(f"pushed {pushed} of {len(chosen)}")
    if failed:
        print("stopped - no script to land in: " + "; ".join(failed))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
