"""FootDust.step sanitizes a non-finite horizontal velocity speed to zero (TEST ONLY). New in pass 28: the magnitude read from AssemblyLinearVelocity is checked for NaN and infinity before canStep; pass 27 round 20 guarded stored phase, not the current velocity speed."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round12Test(unittest.TestCase):
    def test_step_sanitizes_nonfinite_horizontal_speed(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        start = d.index("local function step(dt: number)")
        end = d.index("local running = false", start)
        fn = d[start:end]
        guard = "local speed = (velocity * Vector3.new(1, 0, 1)).Magnitude; if type(speed) ~= \"number\" or speed ~= speed or math.abs(speed) == math.huge then speed = 0 end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if not grounded or not canStep(speed, grounded) then"))

        def safe_speed(vx, vz):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not ok(vx) or not ok(vz):
                return 0.0
            return math.sqrt(vx * vx + vz * vz)

        self.assertEqual(0.0, safe_speed(float("nan"), 2.0))
        self.assertEqual(0.0, safe_speed(math.inf, 2.0))
        self.assertAlmostEqual(5.0, safe_speed(3.0, 4.0), places=9)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootDust.luau").read_bytes(),
            (MAP / "Client/FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
