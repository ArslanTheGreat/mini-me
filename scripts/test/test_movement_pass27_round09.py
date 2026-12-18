"""Movement audit pass 27 round 09: MoveFeel.armFrame recaptures destroyed R6 shoulder joints (TEST ONLY).

New in pass 27: MoveFeel.armFrame now forgets and recaptures the cached shoulder joints when either cached joint lost its Parent, instead of returning with stale destroyed joints forever.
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


class MovementPass27Round09Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        arms = f[f.index("local function armFrame(dt)"):]
        old = "if armState.character ~= character then"
        guard = "if armState.character == character and ((armState.left and not armState.left.Parent) or (armState.right and not armState.right.Parent)) then"
        self.assertIn(old, arms)
        self.assertIn(guard, arms)
        self.assertLess(arms.index(old), arms.index(guard))
        self.assertLess(arms.index(guard), arms.index("if not armState.left or not armState.right or not armState.baseLeft or not armState.baseRight then"))
        part = arms[arms.index(guard):arms.index("if not armState.left or not armState.right")]
        self.assertIn("forgetCharacter()", part)
        self.assertIn("r6Shoulders(character)", part)

        class Joint:
            Parent = object()

        class Arms:
            character = "c"
            left = Joint()
            right = Joint()

        state = Arms()
        state.left.Parent = None
        needs = state.character == "c" and ((state.left and not state.left.Parent) or (state.right and not state.right.Parent))
        self.assertTrue(needs)
        state.left = Joint()
        needs = state.character == "c" and ((state.left and not state.left.Parent) or (state.right and not state.right.Parent))
        self.assertFalse(needs)
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveFeel.luau").read_bytes(),
            (MAP / "Client/MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
