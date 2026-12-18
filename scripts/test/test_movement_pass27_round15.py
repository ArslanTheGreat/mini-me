"""Movement audit pass 27 round 15: Locomotion.pick reads seated and PlatformStand bodies as idle (TEST ONLY).

New in pass 27: Locomotion.pick now returns idle when the Humanoid is seated or PlatformStand, before the move vector picks walk or run.
"""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass27Round15Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        l = code(SRC / "client" / "Locomotion.luau")
        start = l.index("local function pick()")
        end = l.index("local function watch", start)
        fn = l[start:end]
        old = "if state == Enum.HumanoidStateType.Dead or state == Enum.HumanoidStateType.Climbing or state == Enum.HumanoidStateType.Swimming then"
        guard = "if humanoid.Sit == true or humanoid.PlatformStand == true then"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if state == Enum.HumanoidStateType.Jumping then"))

        def pick(state, sit, platform_stand, moving, sprint):
            if state in ("Dead", "Climbing", "Swimming"):
                return "idle"
            if sit or platform_stand:
                return "idle"
            if state == "Jumping":
                return "jump"
            if state == "Freefall":
                return "fall"
            if moving:
                return "run" if sprint else "walk"
            return "idle"

        self.assertEqual("idle", pick("Running", True, False, True, True))
        self.assertEqual("idle", pick("Running", False, True, True, False))
        self.assertEqual("run", pick("Running", False, False, True, True))
        self.assertEqual("walk", pick("Running", False, False, True, False))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/Locomotion.luau").read_bytes(),
            (MAP / "Client/Locomotion.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
