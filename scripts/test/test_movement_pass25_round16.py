"""Movement audit pass 25 round 16: Locomotion.pick reads Climbing and Swimming as idle (TEST ONLY).

New in pass 25: a body in the Climbing or Swimming humanoid state no longer reports walk or run
from its move vector or speed; it reads idle like Dead, so HG_MoveState stays on the ground gait.
"""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass25Round16Test(unittest.TestCase):
    def test_pick_reads_climb_and_swim_as_idle(self) -> None:
        l = code(SRC / "client" / "Locomotion.luau")
        start = l.index("local function pick()")
        end = l.index("local function watch", start)
        fn = l[start:end]
        line = "if state == Enum.HumanoidStateType.Dead or state == Enum.HumanoidStateType.Climbing or state == Enum.HumanoidStateType.Swimming then"
        self.assertIn(line, fn)
        self.assertLess(fn.index(line), fn.index("if state == Enum.HumanoidStateType.Jumping then"))

        def pick(state, move_mag, speed, walk_speed=18, sprint_attr=False, sprint_speed=26):
            if state == "Dead" or state == "Climbing" or state == "Swimming":
                return "idle"
            if state == "Jumping":
                return "jump"
            if state == "Freefall":
                return "fall"
            if move_mag > 0.1 or speed > 1.5:
                sprint = sprint_attr or walk_speed >= sprint_speed - 1
                return "run" if sprint else "walk"
            return "idle"

        self.assertEqual("idle", pick("Climbing", 1.0, 10.0))
        self.assertEqual("idle", pick("Swimming", 1.0, 10.0))
        self.assertEqual("jump", pick("Jumping", 1.0, 10.0))
        self.assertEqual("walk", pick("Running", 1.0, 18.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "Locomotion.luau").read_bytes(),
            (MAP / "Client" / "Locomotion.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
