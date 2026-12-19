"""Parkour.canClimb rejects a non-finite distance or top value (TEST ONLY). New in pass 29: pass 28 round 09 validated the wall normal and length, not the distance and top fields. (TEST ONLY)."""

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


class MovementPass29Round20Test(unittest.TestCase):
    def test_can_climb_rejects_non_finite_distance_and_top(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("function Parkour.canClimb")
        end = p.index("function Parkour.canVault", start)
        fn = p[start:end]
        self.assertIn("if distance == nil or distance ~= distance or math.abs(distance) == math.huge or distance < 0 or distance > C.reach + 1e-6 then", fn)
        self.assertIn("if top == nil or top ~= top or math.abs(top) == math.huge or top <= 0 or top > C.maxTop + 1e-6 then", fn)

        def climb(distance, top, reach=3.0, max_top=8.0):
            if distance is None or distance != distance or abs(distance) == math.inf or distance < 0 or distance > reach + 1e-6:
                return False
            if top is None or top != top or abs(top) == math.inf or top <= 0 or top > max_top + 1e-6:
                return False
            return True

        self.assertFalse(climb(float("nan"), 2.0))
        self.assertFalse(climb(math.inf, 2.0))
        self.assertFalse(climb(2.0, float("nan")))
        self.assertFalse(climb(2.0, math.inf))
        self.assertTrue(climb(2.0, 2.0))
        self.assertFalse(climb(2.0, -1.0))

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
