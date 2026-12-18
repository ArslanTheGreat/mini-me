"""MoveClip.warpPhase accepts numeric strings before the finite guard and keeps the huge-phase reduction. New in pass 46: pass 44 guarded warpPhase huge finite phase; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round15Test(unittest.TestCase):

    def test_warp_phase_accepts_numeric_string(self) -> None:
        m = code(SRC / "shared/MoveClip.luau")
        fn = m[m.index("function MoveClip.warpPhase"):m.index("function MoveClip.swingAt")]
        sguard = 'if type(p) == "string" then p = tonumber(p) or 0 end'
        fguard = 'if type(p) ~= "number" or p ~= p or math.abs(p) == math.huge then p = 0 end'
        self.assertIn(sguard, fn)
        self.assertIn(fguard, fn)
        self.assertLess(fn.index(sguard), fn.index(fguard))
        self.assertIn('if p > 1e6 or p < -1e6 then p = p % 1 end', fn)
        def warp(p):
            if isinstance(p, str):
                try:
                    p = float(p)
                except ValueError:
                    p = 0.0
            if not isinstance(p, (int, float)) or p != p or abs(p) == float("inf"):
                p = 0.0
            if p > 1e6 or p < -1e6:
                p = p % 1.0
            return p
        self.assertAlmostEqual(0.25, warp("0.25"), places=9)
        self.assertEqual(0.0, warp("bad"))
        self.assertEqual(0.0, warp(None))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MoveClip.luau").read_bytes(), (MAP / "Shared/MoveClip.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
