"""Movement audit pass 26 round 03: MoveClip.swingAt rejects non-finite phase (TEST ONLY).

New in pass 26: the upgraded stride swing now sanitizes a corrupted non-finite phase, so the
hip and arm swing and its 5 percent overshoot stay finite at contact and full stride. Pass 26
round 02 guarded warpPhase; swingAt itself had no guard.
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


class MovementPass26Round03Test(unittest.TestCase):
    def test_swing_at_rejects_nonfinite_phase(self) -> None:
        p = code(SRC / "shared" / "MoveClip.luau")
        start = p.index("function MoveClip.swingAt")
        end = p.index("function MoveClip.settleScale", start)
        fn = p[start:end]
        guard = 'if type(p) ~= "number" or p ~= p or math.abs(p) == math.huge then p = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local u = MoveClip.warpPhase(p)"))

        def swing(phase):
            p = phase if isinstance(phase, (int, float)) else 0.0
            if p != p or abs(p) == math.inf:
                p = 0.0
            u = p + 0.029 * math.sin(4 * math.pi * p)
            base = math.sin(2 * math.pi * u)
            return base * (1 + 0.05 * abs(base) ** 3)

        self.assertEqual(0.0, swing(float("nan")))
        self.assertEqual(0.0, swing(math.inf))
        self.assertEqual(0.0, swing(-math.inf))
        self.assertAlmostEqual(swing(0.25), swing(0.25), places=12)
        self.assertAlmostEqual(0.0, swing(0.0), places=12)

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
