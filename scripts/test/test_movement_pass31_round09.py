"""Parkour.step sanitizes a corrupted state.t before the cooldown and timer decrement. New in pass 31: pass 30 round 20 guarded state.cooldown only; a string or NaN state.t errored or became NaN on every timer read. (TEST ONLY)."""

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


class MovementPass31Round09Test(unittest.TestCase):
    def test_step_sanitizes_timer(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        fn = p[start:]
        guard = "local stateT = tonumber(state.t) or 0; if stateT ~= stateT or math.abs(stateT) == math.huge or stateT < 0 then stateT = 0 end; state.t = stateT"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("state.t = math.max(0, (state.t or 0) - dt)"))

        def clean(v, dt):
            t = v if isinstance(v, (int, float)) else 0
            if t != t or abs(t) == math.inf or t < 0:
                t = 0
            return max(0.0, t - dt)

        self.assertEqual(0.0, clean("bad", 1 / 60))
        self.assertEqual(0.0, clean(float("nan"), 1 / 60))
        self.assertEqual(0.0, clean(math.inf, 1 / 60))
        self.assertAlmostEqual(0.5, clean(0.5 + 1 / 60, 1 / 60))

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
