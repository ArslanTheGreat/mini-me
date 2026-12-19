"""MoveClip.phaseStep clamps a negative speed to 0 so the clip phase cannot run backwards. New in pass 32: pass 25 round 05 rejected non-finite phase and dt and guarded speed type, not a finite negative speed; v / stride * stepDt moved the phase backwards. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round05Test(unittest.TestCase):
    def test_phase_step_clamps_negative_speed(self) -> None:
        m = code(SRC / "shared/MoveClip.luau")
        start = m.index("function MoveClip.phaseStep")
        end = m.index("function MoveClip.pose(", start)
        fn = m[start:end]
        needle = "local v = tonumber(speed) or 0; if v ~= v or math.abs(v) == math.huge then v = 0 end; if v < 0 then v = 0 end"
        self.assertIn(needle, fn)
        self.assertLess(fn.index(needle), fn.index("local step = v / stride * stepDt"))

        def phase(phase, dt, speed, stride=4.0):
            v = speed if isinstance(speed, (int, float)) and speed == speed and abs(speed) != float("inf") else 0
            if v < 0:
                v = 0
            return (phase + v / stride * dt) % 1

        self.assertEqual(0.25, phase(0.25, 0.1, -18))
        self.assertAlmostEqual(0.25 + 18 / 4.0 * 0.1, phase(0.25, 0.1, 18), places=9)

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
