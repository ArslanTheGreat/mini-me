"""PlayerMoves.stepSprint sanitizes a non-number, NaN, infinite or negative dt at entry before burst and Parkour maths. New in pass 30: pass 16 guarded dead and seated bodies and pass 29 round 15 guarded the Gale timestamp, not the step dt. (TEST ONLY)."""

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


class MovementPass30Round12Test(unittest.TestCase):
    def test_step_sprint_sanitizes_dt(self) -> None:
        p = code(SRC / "client/PlayerMoves.luau")
        start = p.index("local function stepSprint")
        end = p.index("local function press", start)
        fn = p[start:end]
        needles = (
            'dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def clean_dt(dt):
            v = dt if isinstance(dt, (int, float)) else 0.0
            if v != v or abs(v) == math.inf or v < 0:
                v = 0.0
            return v

        self.assertEqual(0.0, clean_dt("bad"))
        self.assertEqual(0.0, clean_dt(float("nan")))
        self.assertEqual(0.0, clean_dt(math.inf))
        self.assertEqual(0.0, clean_dt(-1.0))
        self.assertAlmostEqual(1 / 60, clean_dt(1 / 60), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
