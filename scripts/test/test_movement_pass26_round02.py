"""Movement audit pass 26 round 02: MoveClip.warpPhase rejects non-finite phase (TEST ONLY).

New in pass 26: the stride phase warp now sanitizes a corrupted non-finite phase before the
sine warp, so the upgraded walk and run swing cannot turn NaN. Pass 25 round 05 guarded phaseStep
and pass 23 round 17 guarded pose and upgradePose; warpPhase never was.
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


class MovementPass26Round02Test(unittest.TestCase):
    def test_warp_phase_rejects_nonfinite_phase(self) -> None:
        p = code(SRC / "shared" / "MoveClip.luau")
        start = p.index("function MoveClip.warpPhase")
        end = p.index("function MoveClip.swingAt", start)
        fn = p[start:end]
        guard = 'if type(p) ~= "number" or p ~= p or math.abs(p) == math.huge then p = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("math.sin(4 * math.pi * p)"))

        def warp(phase):
            p = phase if isinstance(phase, (int, float)) else 0.0
            if p != p or abs(p) == math.inf:
                p = 0.0
            return p + 0.029 * math.sin(4 * math.pi * p)

        self.assertEqual(0.0, warp(float("nan")))
        self.assertEqual(0.0, warp(math.inf))
        self.assertEqual(0.0, warp(-math.inf))
        self.assertAlmostEqual(0.25 + 0.029 * math.sin(4 * math.pi * 0.25), warp(0.25), places=9)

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
