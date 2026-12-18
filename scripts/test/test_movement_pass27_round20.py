"""Movement audit pass 27 round 20: FootDust.step sanitizes corrupted gait phase (TEST ONLY).

New in pass 27: FootDust.step now converts state.phase with tonumber and resets a NaN or infinite phase to 0 before advancing the step contacts, so a corrupted phase cannot stall contacts forever.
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


class MovementPass27Round20Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        guard = 'local prev = tonumber(state.phase) or 0; if prev ~= prev or math.abs(prev) == math.huge then prev = 0 end'
        self.assertIn(guard, d)
        self.assertLess(d.index(guard), d.index("local nextPhase = (prev + dt / cycle) % 1"))
        self.assertLess(d.index("local nextPhase = (prev + dt / cycle) % 1"), d.index("local rightHit, leftHit = contactFrames"))

        def next_phase(phase, dt, cycle):
            try:
                prev = float(phase) if phase is not None else 0.0
            except (TypeError, ValueError):
                prev = 0.0
            if prev != prev or abs(prev) == math.inf:
                prev = 0.0
            return (prev + dt / cycle) % 1.0

        for bad in ["bad", float("nan"), math.inf, -math.inf, None]:
            got = next_phase(bad, 0.016, 0.8)
            self.assertTrue(math.isfinite(got))
            self.assertGreaterEqual(got, 0.0)
            self.assertLess(got, 1.0)
        self.assertAlmostEqual(0.02, next_phase(0, 0.016, 0.8), places=9)
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootDust.luau").read_bytes(),
            (MAP / "Client/FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
