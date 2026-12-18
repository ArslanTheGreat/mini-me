"""FootDust.canStep clears a NaN or infinite speed to 0 so a corrupt velocity cannot fire a step. New in pass 30: pass 16 guarded NaN and negative dt in step and pass 29 round 19 guarded FootIK weight, not the step gate speed. (TEST ONLY)."""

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


class MovementPass30Round15Test(unittest.TestCase):
    def test_can_step_rejects_nonfinite_speed(self) -> None:
        p = code(SRC / "client/FootDust.luau")
        start = p.index("local function canStep")
        end = p.index("FootDust.CRATER =", start)
        fn = p[start:end]
        needles = (
            'local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end; return s >= CONFIG.minStepSpeed',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def can_step(speed, grounded):
            if not grounded:
                return False
            s = speed if isinstance(speed, (int, float)) else 0.0
            if s != s or abs(s) == math.inf:
                s = 0.0
            return s >= 4.0

        self.assertFalse(can_step(math.inf, True))
        self.assertFalse(can_step(float("nan"), True))
        self.assertFalse(can_step("bad", True))
        self.assertTrue(can_step(18.0, True))
        self.assertFalse(can_step(18.0, False))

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
