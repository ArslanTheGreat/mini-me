"""MovePose.step sanitizes non-number, NaN, infinite and negative speed and non-number, NaN or infinite moveX/moveZ at entry. New in pass 31: pass 30 round 01 guarded MovePose.directionOf operands, not the step entry speed, moving test or lean compare. (TEST ONLY)."""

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


class MovementPass31Round01Test(unittest.TestCase):
    def test_step_sanitizes_speed_and_move_operands(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.easeHeadingYaw", start)
        fn = p[start:end]
        needles = (
            "local speed = tonumber(input.speed) or 0; if speed ~= speed or math.abs(speed) == math.huge or speed < 0 then speed = 0 end",
            "local mx, mz = tonumber(input.moveX) or 0, tonumber(input.moveZ) or 0; if mx ~= mx or math.abs(mx) == math.huge then mx = 0 end; if mz ~= mz or math.abs(mz) == math.huge then mz = 0 end; local moving = mx * mx + mz * mz > 0.0001",
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def sanitize_speed(value):
            if not isinstance(value, (int, float)):
                return 0
            if value != value or abs(value) == math.inf or value < 0:
                return 0
            return value

        def moving(mx, mz):
            x = mx if isinstance(mx, (int, float)) and mx == mx and abs(mx) != math.inf else 0
            z = mz if isinstance(mz, (int, float)) and mz == mz and abs(mz) != math.inf else 0
            return x * x + z * z > 0.0001

        self.assertEqual(0, sanitize_speed("bad"))
        self.assertEqual(0, sanitize_speed(math.inf))
        self.assertEqual(0, sanitize_speed(-3))
        self.assertEqual(18, sanitize_speed(18))
        self.assertFalse(moving("bad", 0))
        self.assertFalse(moving(math.inf, float("nan")))
        self.assertTrue(moving(1, 0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovePose.luau").read_bytes(),
            (MAP / "Shared/MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
