#!/usr/bin/env python3
"""pass 140: push the arm swing (PickaxeSwing) into the open BETA place."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import beta_push  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SHARED = "ReplicatedStorage.Shared"

FILES = [
    ("shared/PickaxeSwing.luau", f"{SHARED}.PickaxeSwing"),
]


def main() -> int:
    bad = 0
    for rel, place in FILES:
        source = (SRC / rel).read_text(encoding="utf-8")
        try:
            answer = beta_push.push(place, source, "Edit")
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{place}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    print(f"pushed {len(FILES) - bad} of {len(FILES)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
