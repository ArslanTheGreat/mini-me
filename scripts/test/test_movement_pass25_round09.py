"""Movement audit pass 25 round 09: FootIK.plan rejects non-finite rest, ground and sole (TEST ONLY).

New in pass 25: the foot planting plan now returns nil with reason "bad numbers" for a NaN or
infinite rest height, ground height or sole, so a bad value cannot reach the IK target CFrame.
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


class MovementPass25Round09Test(unittest.TestCase):
    def test_plan_rejects_nonfinite_numbers(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.plan")
        end = f.index("function FootIK.targetFor", start) if "function FootIK.targetFor" in f else f.index("local function rayFilter", start)
        fn = f[start:end]
        self.assertIn('if type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or s < 0 then s = FootIK.SOLE end', fn)
        self.assertIn('if type(restY) ~= "number" or restY ~= restY or math.abs(restY) == math.huge then', fn)
        self.assertIn('if type(groundY) ~= "number" or groundY ~= groundY or math.abs(groundY) == math.huge then', fn)
        self.assertIn('return nil, "bad numbers"', fn)
        self.assertLess(fn.index("math.abs(restY) == math.huge"), fn.index("local delta = (groundY + s) - restY"))
        self.assertLess(fn.index("math.abs(groundY) == math.huge"), fn.index("local delta = (groundY + s) - restY"))

        def finite(v):
            return isinstance(v, (int, float)) and v == v and abs(v) != math.inf

        def plan(restY, groundY, sole=None):
            s = sole if sole is not None else 0.15
            if not finite(s):
                s = 0.15
            if not finite(restY):
                return (None, "bad numbers")
            if groundY is None:
                return (None, "no ground")
            if not finite(groundY):
                return (None, "bad numbers")
            delta = (groundY + s) - restY
            if abs(delta) <= 0.05:
                return (None, "flat")
            if delta > 1.2:
                return (None, "too high")
            if delta < -0.8:
                return (None, "too low")
            return (delta, None)

        self.assertEqual((None, "bad numbers"), plan(float("nan"), 0.0))
        self.assertEqual((None, "bad numbers"), plan(0.0, math.inf))
        delta_bad_sole, reason_bad_sole = plan(0.0, 0.0, float("nan"))
        self.assertIsNone(reason_bad_sole)
        self.assertAlmostEqual(0.15, delta_bad_sole, places=6)
        delta, reason = plan(0.0, 0.2)
        self.assertIsNone(reason)
        self.assertAlmostEqual(0.35, delta, places=6)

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
