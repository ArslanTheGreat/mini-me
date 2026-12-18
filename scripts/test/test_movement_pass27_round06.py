"""Movement audit pass 27 round 06: MoveClip.warpPhase reduces a huge finite phase before the sine (TEST ONLY).

New in pass 27: MoveClip.warpPhase now reduces a finite phase beyond 1e6 by modulo 1 before the 4*pi*p warp, so a huge phase cannot overflow or stay huge.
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


class MovementPass27Round06Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        m = code(SRC / "shared" / "MoveClip.luau")
        start = m.index("function MoveClip.warpPhase")
        end = m.index("function MoveClip.swingAt", start)
        fn = m[start:end]
        guard = 'if p > 1e6 or p < -1e6 then p = p % 1 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("p = 0 end"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("return p + cfg.warp"))

        def warp(p):
            if not isinstance(p, (int, float)) or p != p or abs(p) == math.inf:
                p = 0.0
            if p > 1e6 or p < -1e6:
                p = math.fmod(p, 1.0)
            return p + 0.029 * math.sin(4 * math.pi * p)

        for huge in [1e308, -1e308, 1e7]:
            value = warp(huge)
            self.assertTrue(math.isfinite(value))
            self.assertLess(abs(value), 2.0)
        self.assertAlmostEqual(0.25 + 0.029 * math.sin(math.pi), warp(0.25), places=9)
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MoveClip.luau").read_bytes(),
            (MAP / "Shared/MoveClip.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
