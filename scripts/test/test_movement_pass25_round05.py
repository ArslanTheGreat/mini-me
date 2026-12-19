"""Movement audit pass 25 round 05: MoveClip.phaseStep rejects non-finite phase and dt (TEST ONLY).

New in pass 25: the stride phase step now holds or resets a NaN or infinite phase and ignores
a NaN, infinite or negative dt instead of poisoning the gait phase.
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


class MovementPass25Round05Test(unittest.TestCase):
    def test_phase_step_rejects_nonfinite_inputs(self) -> None:
        m = code(SRC / "shared" / "MoveClip.luau")
        start = m.index("function MoveClip.phaseStep")
        end = m.index("function MoveClip.upscale", start) if "function MoveClip.upscale" in m else m.index("function MoveClip.pose", start)
        fn = m[start:end]
        self.assertIn('local p = tonumber(phase) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end', fn)
        self.assertIn('local stepDt = tonumber(dt) or 0; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 0 end', fn)
        self.assertIn('local v = tonumber(speed) or 0; if v ~= v or math.abs(v) == math.huge then v = 0 end', fn)
        self.assertIn("return (p + step) % 1", fn)

        def phase_step(phase, dt, speed, stride=4.0):
            p = phase if isinstance(phase, (int, float)) else 0
            if p != p or abs(p) == math.inf:
                p = 0
            step_dt = dt if isinstance(dt, (int, float)) else 0
            if step_dt != step_dt or abs(step_dt) == math.inf or step_dt < 0:
                step_dt = 0
            v = speed if isinstance(speed, (int, float)) else 0
            if v != v or abs(v) == math.inf:
                v = 0
            step = v / stride * step_dt
            return (p + step) % 1

        self.assertAlmostEqual(0.075, phase_step(float("nan"), 1 / 60, 18), places=6)
        self.assertEqual(0.5, phase_step(0.5, float("nan"), 18))
        self.assertEqual(0.5, phase_step(0.5, -1, 18))
        self.assertAlmostEqual(0.65, phase_step(0.5, 1 / 30, 18, 4.0), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "MoveClip.luau").read_bytes(),
            (MAP / "Shared" / "MoveClip.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
