"""MoveFeel.armFrame sanitizes a non-number, NaN, infinite or negative dt before easing the arm weight. New in pass 31: pass 26 guarded arm weight and pass 29 guarded horizontal speed, not the frame time; a bad dt errored or jumped the weight. (TEST ONLY)."""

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


class MovementPass31Round19Test(unittest.TestCase):
    def test_arm_frame_sanitizes_dt(self) -> None:
        f = code(SRC / "client/MoveFeel.luau")
        start = f.index("local function armFrame(dt)")
        fn = f[start:]
        guard = "local stepDt = tonumber(dt) or 1 / 60; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 1 / 60 end"
        self.assertIn(guard, fn)
        self.assertIn("armState.weight = MovePose.ease(armState.weight, target, stepDt, seconds)", fn)
        self.assertLess(fn.index(guard), fn.index("armState.weight = MovePose.ease(armState.weight, target, stepDt, seconds)"))

        def clean(v):
            d = v if isinstance(v, (int, float)) else 1 / 60
            if d != d or abs(d) == math.inf or d < 0:
                d = 1 / 60
            return d

        self.assertAlmostEqual(1 / 60, clean("bad"))
        self.assertAlmostEqual(1 / 60, clean(float("nan")))
        self.assertAlmostEqual(1 / 60, clean(math.inf))
        self.assertAlmostEqual(1 / 60, clean(-1))
        self.assertAlmostEqual(0.02, clean(0.02))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveFeel.luau").read_bytes(),
            (MAP / "Client/MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
