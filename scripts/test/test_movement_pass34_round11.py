"""FootIK.plan clamps a finite negative sole thickness to FootIK.SOLE. New in pass 34: pass 26/27/29/32 guarded non-finite sole and weight paths in step and targetFor, not a negative finite sole passed to plan; a negative sole produced a below-ground delta. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round11Test(unittest.TestCase):
    def test_plan_clamps_negative_sole(self) -> None:
        f = code(SRC / "client/FootIK.luau")
        start = f.index("function FootIK.plan")
        end = f.index("function FootIK.targetFor", start)
        fn = f[start:end]
        guard = 'if type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or s < 0 then s = FootIK.SOLE end'
        self.assertIn(guard, fn)

        def plan(restY, groundY, sole=0.15):
            s = sole if isinstance(sole, (int, float)) and sole == sole and abs(sole) != float("inf") and sole >= 0 else 0.15
            delta = (groundY + s) - restY
            if abs(delta) <= 0.05:
                return None, "flat"
            if delta > 1.20:
                return None, "too high"
            if delta < -0.80:
                return None, "too low"
            return delta, None

        self.assertEqual((1.15, None), plan(0.0, 1.0, -1.0))
        self.assertEqual((0.15, None), plan(0.0, 0.0, -1.0))
        self.assertEqual((0.25, None), plan(0.0, 0.1, 0.15))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
