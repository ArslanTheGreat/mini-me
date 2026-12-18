"""Movement audit pass 25 round 01: MovePose.alpha rejects non-finite ease seconds (TEST ONLY).

New in pass 25: the ease-time helper itself now holds a value still for a NaN or infinite
seconds argument instead of returning NaN into every turn, lean, sprint and FOV ease.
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


class MovementPass25Round01Test(unittest.TestCase):
    def test_alpha_rejects_nonfinite_seconds(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.alpha")
        end = p.index("function MovePose.ease(", start)
        fn = p[start:end]
        guard = 'if type(seconds) ~= "number" or seconds ~= seconds or math.abs(seconds) == math.huge then return 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if seconds <= 0 then return 1 end"))

        def alpha(dt, seconds):
            if not dt or dt != dt or dt <= 0:
                return 0.0
            if (not isinstance(seconds, (int, float))) or seconds != seconds or abs(seconds) == math.inf:
                return 0.0
            if seconds <= 0:
                return 1.0
            return 1 - 0.1 ** (dt / seconds)

        self.assertEqual(0.0, alpha(1 / 60, float("nan")))
        self.assertEqual(0.0, alpha(1 / 60, math.inf))
        self.assertEqual(0.0, alpha(1 / 60, "bad"))
        self.assertEqual(1.0, alpha(1 / 60, 0))
        self.assertAlmostEqual(1 - 0.1 ** ((1 / 60) / 0.18), alpha(1 / 60, 0.18), places=9)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "MovePose.luau").read_bytes(),
            (MAP / "Shared" / "MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
