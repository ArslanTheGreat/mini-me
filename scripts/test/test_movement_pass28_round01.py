"""MovePose.leanFor rejects a non-number speed instead of comparing a string to the walk baseline (TEST ONLY). New in pass 28: leanFor now checks type(speed) == "number"; pass 27 round 03 guarded state.speed in step, not this exported helper."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round01Test(unittest.TestCase):
    def test_lean_for_rejects_non_number_speed(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.leanFor")
        end = p.index("MovePose.directionOf", start)
        fn = p[start:end]
        self.assertIn('if type(speed) ~= "number" then speed = nil end; if not speed or speed ~= speed or speed <= walk then', fn)

        def lean_for(speed):
            if not isinstance(speed, (int, float)) or speed != speed or speed <= 18:
                return 3.0
            if speed >= 26:
                return 8.0
            k = (speed - 18) / 8.0
            smooth = k * k * (3 - 2 * k)
            return 3.0 + 5.0 * smooth

        self.assertEqual(3.0, lean_for("18"))
        self.assertEqual(3.0, lean_for(None))
        self.assertEqual(3.0, lean_for(float("nan")))
        self.assertAlmostEqual(3.0, lean_for(18), places=9)
        self.assertGreater(lean_for(22), 3.0)
        self.assertEqual(8.0, lean_for(26))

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
