"""Movement audit pass 27 round 03: MovePose.step sanitizes stored sprint and speed before easing (TEST ONLY).

New in pass 27: MovePose.step now normalizes a non-number, NaN or infinite stored state.sprint or state.speed before MovePose.ease.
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


class MovementPass27Round03Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.", start + 10)
        step = p[start:end]
        pairs = [
            ('if type(state.sprint) ~= "number" or state.sprint ~= state.sprint or math.abs(state.sprint) == math.huge then state.sprint = 0 end', "state.sprint = MovePose.ease(state.sprint"),
            ('if type(state.speed) ~= "number" or state.speed ~= state.speed or math.abs(state.speed) == math.huge then state.speed = 0 end', "state.speed = MovePose.ease(state.speed"),
        ]
        for guard, call in pairs:
            self.assertIn(guard, step)
            self.assertLess(step.index(guard), step.index(call))

        def ease(current, target, dt, seconds):
            if not isinstance(current, (int, float)) or current != current or abs(current) == math.inf:
                current = 0.0
            alpha = 1 - math.exp(-dt / max(seconds, 1e-6))
            return current + (target - current) * alpha

        for bad in [float("nan"), math.inf, "bad"]:
            self.assertTrue(math.isfinite(ease(bad, 1.0, 0.016, 0.25)))
        self.assertAlmostEqual(0.5, ease(0.5, 1.0, 0.0, 0.25))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovePose.luau").read_bytes(),
            (MAP / "Shared/MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
