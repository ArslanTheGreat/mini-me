"""Movement audit pass 27 round 01: MovePose.tuckAt rejects non-number and non-finite elapsed (TEST ONLY).

New in pass 27: the double-jump tuck sampler now refuses a non-number, NaN or infinite elapsed
time before the comparison against the 0.20 s tuck window, so a bad timestamp returns zero tuck
instead of erroring or poisoning the 65 degree hip tuck. Pass 26 round 01 guarded easeLift and
pass 24 round 05 guarded easePose; tuckAt had no type or infinity guard.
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


class MovementPass27Round01Test(unittest.TestCase):
    def test_tuck_at_rejects_non_number_and_nonfinite_elapsed(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.tuckAt")
        end = p.index("MovePose.STRIDE =", start)
        fn = p[start:end]
        guard = 'if type(elapsed) ~= "number" or elapsed ~= elapsed or math.abs(elapsed) == math.huge then return 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if not elapsed or elapsed ~= elapsed"))

        def tuck_at(elapsed):
            if not isinstance(elapsed, (int, float)) or elapsed != elapsed or abs(elapsed) == math.inf:
                return 0.0
            if not elapsed or elapsed <= 0 or elapsed >= 0.20:
                return 0.0
            peak = 0.10
            seconds = 0.20
            k = elapsed / peak if elapsed <= peak else (seconds - elapsed) / (seconds - peak)
            k = max(0.0, min(1.0, k))
            return k * k * (3 - 2 * k)

        self.assertEqual(0.0, tuck_at(float("nan")))
        self.assertEqual(0.0, tuck_at(math.inf))
        self.assertEqual(0.0, tuck_at("0.05"))
        self.assertEqual(0.0, tuck_at(None))
        self.assertAlmostEqual(1.0, tuck_at(0.10), places=9)
        self.assertGreater(tuck_at(0.05), 0.0)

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
