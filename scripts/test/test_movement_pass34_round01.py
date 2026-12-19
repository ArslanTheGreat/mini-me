"""MovePose.step clamps a finite negative stored state.speed to 0 before the ease. New in pass 34: pass 27 round 03 normalized non-number, NaN and infinite stored speed; pass 33 guarded ease operands, not a finite negative stored speed. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round01Test(unittest.TestCase):
    def test_step_clamps_negative_stored_speed(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.", start + 10)
        step = p[start:end]
        guard = 'if type(state.speed) ~= "number" or state.speed ~= state.speed or math.abs(state.speed) == math.huge then state.speed = 0 end'
        clamp = "if state.speed < 0 then state.speed = 0 end"
        self.assertIn(guard, step)
        self.assertIn(clamp, step)
        self.assertLess(step.index(guard), step.index(clamp))
        self.assertLess(step.index(clamp), step.index("state.speed = MovePose.ease(state.speed"))

        def clean(current):
            if not isinstance(current, (int, float)) or current != current or abs(current) == float("inf"):
                current = 0.0
            if current < 0:
                current = 0.0
            return current

        self.assertEqual(0.0, clean(-5.0))
        self.assertEqual(0.0, clean(-0.01))
        self.assertEqual(3.5, clean(3.5))
        self.assertEqual(0.0, clean(float("nan")))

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
