"""Movement audit pass 26 round 07: FootIK.step sanitizes the stored sole before the planted recompute (TEST ONLY).

New in pass 26: the planted branch used the raw stored Sole value in its ground target when
plan had already fallen back to the default, so a corrupted non-finite Sole still produced a
NaN target. step now sanitizes Sole to FootIK.SOLE before plan and uses that value in the
planted recompute. Pass 25 rounds 09 and 10 guarded plan and the fade dt, not this branch.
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


class MovementPass26Round07Test(unittest.TestCase):
    def test_step_sanitizes_sole_before_planted_recompute(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.step")
        end = f.index("function FootIK.start", start)
        fn = f[start:end]
        guard = 'local sole = state[leg.name .. "Sole"]; if type(sole) ~= "number" or sole ~= sole or math.abs(sole) == math.huge then sole = FootIK.SOLE end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local delta, reason = FootIK.plan(to.Y, groundY, sole)"))
        self.assertIn("delta = (groundY + sole) - to.Y", fn)
        self.assertNotIn("(groundY + (sole or FootIK.SOLE)) - to.Y", fn)

        def planted_delta(ground_y, raw_sole, foot_y, default=0.15):
            sole = raw_sole if isinstance(raw_sole, (int, float)) and raw_sole == raw_sole and abs(raw_sole) != math.inf else default
            return (ground_y + sole) - foot_y

        self.assertAlmostEqual(0.15, planted_delta(0.0, float("nan"), 0.0), places=9)
        self.assertAlmostEqual(0.15, planted_delta(0.0, math.inf, 0.0), places=9)
        self.assertAlmostEqual(0.30, planted_delta(0.0, 0.30, 0.0), places=9)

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
