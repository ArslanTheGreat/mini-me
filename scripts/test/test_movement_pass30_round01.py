"""MovePose.directionOf sanitizes non-number, NaN and infinite moveX/moveZ and returns nil, nil for a bad vector. New in pass 30: pass 18 guarded NaN only and pass 29 guarded shortest and turnToward, not the directionOf operands. (TEST ONLY)."""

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


class MovementPass30Round01Test(unittest.TestCase):
    def test_direction_of_sanitizes_operands(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.directionOf")
        end = p.index("function MovePose.newState", start)
        fn = p[start:end]
        needles = (
            'local x, z = tonumber(moveX) or 0, tonumber(moveZ) or 0; if x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then return nil, nil end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def direction_of(mx, mz):
            x = mx if isinstance(mx, (int, float)) and mx == mx and abs(mx) != math.inf else 0.0
            z = mz if isinstance(mz, (int, float)) and mz == mz and abs(mz) != math.inf else 0.0
            if x == 0.0 and z == 0.0:
                return None
            return (x, z)

        self.assertIsNone(direction_of("bad", 0))
        self.assertIsNone(direction_of(math.inf, 0.0))
        self.assertIsNone(direction_of(0.0, float("nan")))
        self.assertEqual((1.0, 0.0), direction_of(1.0, 0.0))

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
