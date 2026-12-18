"""Movement audit pass 27 round 08: MoveStride.frame rejects an infinite flat look magnitude (TEST ONLY).

New in pass 27: MoveStride.frame now restores the rig and returns when flatLook.Magnitude is infinite as well as NaN or near zero, before flatLook.Unit.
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


class MovementPass27Round08Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        frame = s[s.index("local function frame(dt)"):]
        guard = 'if flatLook.Magnitude ~= flatLook.Magnitude or flatLook.Magnitude == math.huge or flatLook.Magnitude < 0.001 then'
        self.assertIn(guard, frame)
        self.assertLess(frame.index(guard), frame.index("flatLook = flatLook.Unit"))

        def guard_fires(mag):
            return mag != mag or mag == math.inf or mag < 0.001

        self.assertTrue(guard_fires(float("nan")))
        self.assertTrue(guard_fires(math.inf))
        self.assertTrue(guard_fires(0.0))
        self.assertFalse(guard_fires(1.0))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveStride.luau").read_bytes(),
            (MAP / "Client/MoveStride.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
