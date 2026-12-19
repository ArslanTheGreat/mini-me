"""MoveClip.phaseStep rejects a finite dt whose phase step overflows instead of returning a NaN phase. New in pass 34: pass 25 round 05 rejected non-finite phase and dt and pass 32 round 05 clamped a negative speed, not a huge finite dt that made v / stride * stepDt infinite. (TEST ONLY)."""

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


class MovementPass34Round02Test(unittest.TestCase):
    def test_phase_step_overflow_guard(self) -> None:
        m = code(SRC / "shared/MoveClip.luau")
        start = m.index("function MoveClip.phaseStep")
        end = m.index("function MoveClip.pose", start)
        fn = m[start:end]
        step_line = "local step = v / stride * stepDt"
        guard = "if step ~= step or math.abs(step) == math.huge then"
        self.assertIn(step_line, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(step_line), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("return (p + step) % 1"))

        def phase_step(phase, dt, speed, stride=4.08):
            if not isinstance(dt, (int, float)) or dt != dt or abs(dt) == math.inf or dt < 0:
                dt = 0.0
            if not isinstance(speed, (int, float)) or speed != speed or abs(speed) == math.inf or speed < 0:
                speed = 0.0
            step = speed / stride * dt
            if step != step or abs(step) == math.inf:
                return phase
            return (phase + step) % 1

        self.assertEqual(0.25, phase_step(0.25, 1e308, 18.0))
        self.assertEqual(0.25, phase_step(0.25, -1.0, 18.0))
        self.assertAlmostEqual(0.9 + 18.0 / 4.08 * 0.25 - 2.0, phase_step(0.9, 0.25, 18.0), places=9)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MoveClip.luau").read_bytes(),
            (MAP / "Shared/MoveClip.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
