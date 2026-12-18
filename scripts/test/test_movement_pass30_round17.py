"""FootDust.step treats an infinite dt as a bad frame time and sets it to 0 before updateChunks and the gait phase. New in pass 30: pass 16 guarded NaN and negative dt, pass 29 round 12 guarded infinite dt in MoveStride.frame, not FootDust.step. (TEST ONLY)."""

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


class MovementPass30Round17Test(unittest.TestCase):
    def test_step_treats_infinite_dt_as_zero(self) -> None:
        p = code(SRC / "client/FootDust.luau")
        start = p.index("local function step(dt: number)")
        end = p.index("local running = false", start)
        fn = p[start:end]
        needles = (
            'if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end; updateChunks(dt)',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def clean(dt):
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0 or abs(dt) == math.inf:
                return 0.0
            return dt

        self.assertEqual(0.0, clean(math.inf))
        self.assertEqual(0.0, clean(float("nan")))
        self.assertEqual(0.0, clean(-1.0))
        self.assertEqual(0.0, clean("bad"))
        self.assertAlmostEqual(1 / 60, clean(1 / 60), places=6)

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
