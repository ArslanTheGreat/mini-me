"""Movement audit pass 26 round 01: MovePose.easeLift rejects non-finite current and target (TEST ONLY).

New in pass 26: the step-lift ease now sanitizes a corrupted non-finite current or target
before the rise/fall choice, so a bad step-height target holds a finite lift instead of NaN
into the R6 root lift. Pass 24 round 05 guarded easePose only; easeLift never was.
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


class MovementPass26Round01Test(unittest.TestCase):
    def test_ease_lift_rejects_nonfinite_current_and_target(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.easeLift")
        end = p.index("MovePose.TUCK", start)
        fn = p[start:end]
        cur = 'if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end'
        tgt = 'if type(target) ~= "number" and type(target) ~= "string" then target = 0 end; target = tonumber(target) or 0; if target ~= target or math.abs(target) == math.huge then target = 0 end'
        self.assertIn(cur, fn)
        self.assertIn(tgt, fn)
        self.assertLess(fn.index(cur), fn.index("local seconds = if target > current"))
        self.assertLess(fn.index(tgt), fn.index("local seconds = if target > current"))

        def ease_lift(current, target, dt):
            if not isinstance(current, (int, float)) or current != current or abs(current) == math.inf:
                current = 0.0
            if not isinstance(target, (int, float)) or target != target or abs(target) == math.inf:
                target = 0.0
            seconds = 0.08 if target > current else 0.12
            alpha = 1 - 0.1 ** (dt / seconds)
            return current + (target - current) * alpha

        self.assertEqual(0.0, ease_lift(float("nan"), float("nan"), 1 / 60))
        self.assertFalse(math.isnan(ease_lift(0.18, float("nan"), 1 / 60)))
        self.assertGreater(ease_lift(0.18, float("inf"), 1 / 60), 0.0)
        self.assertAlmostEqual(0.18 + (0.0 - 0.18) * (1 - 0.1 ** ((1 / 60) / 0.12)), ease_lift(0.18, 0.0, 1 / 60), places=9)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "MovePose.luau").read_bytes(),
            (MAP / "Shared" / "MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
