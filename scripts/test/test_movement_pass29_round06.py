"""MoveClip.pose sanitizes non-finite phase and reduces a huge finite phase before dispatching to the pose (TEST ONLY). New in pass 29: pass 26 guarded warpPhase and swingAt, not the public pose entry. (TEST ONLY)."""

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


class MovementPass29Round06Test(unittest.TestCase):
    def test_pose_sanitizes_phase(self) -> None:
        c = code(SRC / "shared" / "MoveClip.luau")
        start = c.index("function MoveClip.pose(")
        end = c.index("function MoveClip.upgradePose", start)
        fn = c[start:end]
        guard = "p = tonumber(p) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end; if math.abs(p) > 1e6 then p = p % 1 end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("return MoveClip.upgradePose(name, p, dir)"))

        def clean_phase(p):
            p = p if isinstance(p, (int, float)) else 0.0
            if p != p or abs(p) == math.inf:
                p = 0.0
            if abs(p) > 1e6:
                p = p % 1.0
            return p

        self.assertEqual(0.0, clean_phase(float("nan")))
        self.assertEqual(0.0, clean_phase(math.inf))
        self.assertEqual(0.0, clean_phase("bad"))
        self.assertAlmostEqual(1e7 % 1.0, clean_phase(1e7), places=9)
        self.assertEqual(0.25, clean_phase(0.25))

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
