"""Movement audit pass 25 round 02: MoveClip.settleScale rejects non-finite stop-settle time (TEST ONLY).

New in pass 25: the 0.20 s stop-settle scale now closes to 0 for a NaN or infinite time
instead of returning NaN into the walk/run stop pose.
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


class MovementPass25Round02Test(unittest.TestCase):
    def test_settle_scale_rejects_nonfinite_time(self) -> None:
        m = code(SRC / "shared" / "MoveClip.luau")
        start = m.index("function MoveClip.settleScale")
        end = m.index("function MoveClip.strideFor", start)
        fn = m[start:end]
        guard = 'if type(t) ~= "number" or t ~= t or math.abs(t) == math.huge then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if t <= 0 then"))

        def settle(t):
            if not isinstance(t, (int, float)) or t != t or abs(t) == math.inf:
                return 0.0
            if t <= 0:
                return 1.0
            if t >= 0.20:
                return 0.0
            u = t / 0.20
            base = (1 - u) ** 2
            if u <= 0.8:
                return base
            k = (u - 0.8) / 0.2
            return base - 0.05 * math.sin(math.pi * k)

        self.assertEqual(0.0, settle(float("nan")))
        self.assertEqual(0.0, settle(math.inf))
        self.assertEqual(0.0, settle("bad"))
        self.assertEqual(1.0, settle(0))
        self.assertAlmostEqual(0.5625, settle(0.05), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "MoveClip.luau").read_bytes(),
            (MAP / "Shared" / "MoveClip.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
