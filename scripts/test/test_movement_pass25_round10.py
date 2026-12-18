"""Movement audit pass 25 round 10: FootIK.step sanitizes dt for the fade (TEST ONLY).

New in pass 25: the foot planting fade now uses a finite non-negative step time so a NaN dt
cannot write a NaN IK weight and a negative dt cannot fade the foot the wrong way.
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


class MovementPass25Round10Test(unittest.TestCase):
    def test_step_sanitizes_dt_before_fade(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.step")
        end = f.index("function FootIK.start", start)
        fn = f[start:end]
        guard = 'local stepDt = tonumber(dt) or 0; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 0 end'
        self.assertIn(guard, fn)
        self.assertIn("local rate = if FootIK.FADE > 0 then stepDt / FootIK.FADE else 1", fn)
        self.assertLess(fn.index(guard), fn.index("weight = math.min(wanted, weight + rate)"))

        def fade(weight, wanted, dt, fade_seconds=0.12):
            step_dt = dt if isinstance(dt, (int, float)) else 0
            if step_dt != step_dt or abs(step_dt) == math.inf or step_dt < 0:
                step_dt = 0
            rate = step_dt / fade_seconds if fade_seconds > 0 else 1
            if wanted > weight:
                weight = min(wanted, weight + rate)
            elif wanted < weight:
                weight = max(wanted, weight - rate)
            return weight

        self.assertEqual(0.0, fade(0.0, 1.0, float("nan")))
        self.assertEqual(0.0, fade(0.0, 1.0, -1.0))
        self.assertEqual(0.5, fade(0.5, 0.0, float("nan")))
        self.assertAlmostEqual(0.5, fade(0.0, 1.0, 0.06), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "FootIK.luau").read_bytes(),
            (MAP / "Client" / "FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
