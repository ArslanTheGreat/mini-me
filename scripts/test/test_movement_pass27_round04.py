"""Movement audit pass 27 round 04: MovePoseRunner.turn sanitizes runner.state.speed before moving01 (TEST ONLY).

New in pass 27: MovePoseRunner.turn now normalizes a non-number, NaN or infinite runner.state.speed before the moving01 bank and waist scale while keeping the pinned moving01 line.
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


class MovementPass27Round04Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.turn(")
        end = r.index("function MovePoseRunner.walkReverse", start)
        fn = r[start:end]
        guard = 'local speedNow = runner.state.speed; if type(speedNow) ~= "number" or speedNow ~= speedNow or math.abs(speedNow) == math.huge then runner.state.speed = 0 end; local moving01 = math.clamp((runner.state.speed or 0) / MovePose.WALK_SPEED, 0, 1)'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("runner.state.speed = 0 end"), fn.index("local moving01 = math.clamp"))
        self.assertIn("local moving01 = math.clamp((runner.state.speed or 0) / MovePose.WALK_SPEED, 0, 1)", fn)

        def moving01(speed):
            if not isinstance(speed, (int, float)) or speed != speed or abs(speed) == math.inf:
                speed = 0.0
            return max(0.0, min(1.0, speed / 18.0))

        for bad in [float("nan"), math.inf, "bad", -3]:
            value = moving01(bad)
            self.assertTrue(math.isfinite(value))
            self.assertGreaterEqual(value, 0.0)
        self.assertEqual(1.0, moving01(26))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MovePoseRunner.luau").read_bytes(),
            (MAP / "Client/MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
