"""Parkour.step sanitizes a corrupted non-number, NaN, infinite or negative state.height to 0 before the plan output. New in pass 36: pass 35 guarded Parkour.step dt, fallSpeed, cooldown, state.t, state.uses and state.energy, not stored state.height; a string height reached the returned plan. (TEST ONLY)."""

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


class MovementPass36Round02Test(unittest.TestCase):
    def test_step_sanitizes_state_height(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        step = p[p.index("function Parkour.step"):]
        guard = 'state.height = tonumber(state.height) or 0; if state.height ~= state.height or math.abs(state.height) == math.huge or state.height < 0 then state.height = 0 end'
        self.assertIn(guard, step)
        self.assertLess(step.index(guard), step.index("local base = if input.sprint"))

        def height(value):
            h = 0.0
            if isinstance(value, (int, float, str)) and not isinstance(value, bool):
                try:
                    h = float(value)
                except ValueError:
                    h = 0.0
            if h != h or abs(h) == math.inf or h < 0:
                h = 0.0
            return h

        self.assertEqual(0.0, height("bad"))
        self.assertEqual(0.0, height(float("nan")))
        self.assertEqual(0.0, height(math.inf))
        self.assertEqual(0.0, height(-2.0))
        self.assertEqual(2.0, height(2.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
