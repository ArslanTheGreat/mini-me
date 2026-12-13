#!/usr/bin/env python3
"""Pass 154: push the pickaxe fallback and the Ninja locomotion set into the open BETA place."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import beta_push  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVER = "ServerScriptService.BetaServer"
CLIENT = "StarterPlayer.StarterPlayerScripts.BetaClient"
SHARED = "ReplicatedStorage.Shared"

FILES = [
    ("shared/Pickaxe.luau", f"{SHARED}.Pickaxe"),
    ("shared/PickaxeClip.luau", f"{SHARED}.PickaxeClip"),
    ("shared/PickaxeMotorChain.luau", f"{SHARED}.PickaxeMotorChain"),
    ("shared/Tools.luau", f"{SHARED}.Tools"),
    ("shared/LocomotionSet.luau", f"{SHARED}.LocomotionSet"),
    ("client/Locomotion.luau", f"{CLIENT}.Locomotion"),
    ("server/ToolOwn.luau", f"{SERVER}.ToolOwn"),
]


def main() -> int:
    bad = 0
    for rel, place in FILES:
        source = (SRC / rel).read_text(encoding="utf-8")
        try:
            answer = beta_push.push(place, source)
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{place}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    print(f"pass 154: {len(FILES) - bad} of {len(FILES)} pushed" if bad == 0 else f"pass 154: {bad} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
