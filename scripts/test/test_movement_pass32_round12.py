"""Parkour.step sanitizes input.fallSpeed before the landing roll gate. New in pass 32: the roll gate compared input.fallSpeed straight to CFG.roll.minFall; a string errored on the compare and NaN failed the gate silently. (TEST ONLY)."""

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


class MovementPass32Round12Test(unittest.TestCase):
    def test_step_sanitizes_fall_speed(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("return Parkour", start)
        fn = p[start:end]
        guard = "local fallSpeed = tonumber(input.fallSpeed) or 0; if fallSpeed ~= fallSpeed or math.abs(fallSpeed) == math.huge then fallSpeed = 0 end"
        self.assertIn(guard, fn)
        self.assertIn("fallSpeed >= CFG.roll.minFall", fn)
        self.assertNotIn("(input.fallSpeed or 0) >= CFG.roll.minFall", fn)
        self.assertLess(fn.index(guard), fn.index("fallSpeed >= CFG.roll.minFall"))

        def land_roll(fall_speed, min_fall=40):
            v = fall_speed if isinstance(fall_speed, (int, float)) and fall_speed == fall_speed and abs(fall_speed) != math.inf else 0
            return v >= min_fall

        self.assertFalse(land_roll("45"))
        self.assertFalse(land_roll(float("nan")))
        self.assertTrue(land_roll(41))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/Parkour.luau").read_bytes(),
            (MAP / "Shared/Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
