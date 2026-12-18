"""MovePose.alpha returns 0 for a non-number dt instead of comparing a string, table or boolean to 0. New in pass 32: pass 25 round 01 guarded non-finite ease seconds and earlier passes checked NaN/infinite dt, not a non-number dt; `dt <= 0` errored on a non-number. (TEST ONLY)."""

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


class MovementPass32Round01Test(unittest.TestCase):
    def test_alpha_rejects_non_number_dt(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.alpha")
        end = p.index("function MovePose.ease(", start)
        fn = p[start:end]
        needle = 'if type(dt) ~= "number" then return 0 end; if not dt or dt ~= dt or dt <= 0 then'
        self.assertIn(needle, fn)
        self.assertLess(fn.index(needle), fn.index("if seconds <= 0 then return 1 end"))

        def alpha(dt, seconds=0.18):
            if not isinstance(dt, (int, float)) or isinstance(dt, bool):
                return 0
            if not dt or dt != dt or dt <= 0:
                return 0
            if not isinstance(seconds, (int, float)) or seconds != seconds or abs(seconds) == math.inf:
                return 0
            if seconds <= 0:
                return 1
            return 1 - 0.1 ** (dt / seconds)

        self.assertEqual(0, alpha("bad"))
        self.assertEqual(0, alpha({}))
        self.assertEqual(0, alpha(True))
        self.assertEqual(0, alpha(float("nan")))
        self.assertEqual(0, alpha(0))
        self.assertAlmostEqual(1 - 0.1 ** ((1 / 60) / 0.18), alpha(1 / 60, 0.18), places=9)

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
