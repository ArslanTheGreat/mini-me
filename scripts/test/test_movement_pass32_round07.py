"""SprintStamina.step clamps a negative stored state.pause to 0. New in pass 32: pass 30 round 07 sanitized a non-number, NaN or infinite stored pause, not a finite negative pause; the bar delayed its refill for the whole negative time. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round07Test(unittest.TestCase):
    def test_step_clamps_negative_stored_pause(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.step")
        end = p.index("function SprintStamina.spend", start)
        fn = p[start:end]
        guard = "state.pause = tonumber(state.pause) or 0; if state.pause ~= state.pause or math.abs(state.pause) == math.huge then state.pause = 0 end; if state.pause < 0 then state.pause = 0 end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if wantsSprint == true"))

        def clean(value):
            v = value if isinstance(value, (int, float)) and value == value and abs(value) != float("inf") else 0
            return v if v >= 0 else 0

        self.assertEqual(0, clean(-10))
        self.assertEqual(0.3, clean(0.3))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/SprintStamina.luau").read_bytes(),
            (MAP / "Shared/SprintStamina.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
