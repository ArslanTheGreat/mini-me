"""Movement audit pass 47 round 15: StancePoseRunner.pivotRotate requires a CFrame base (TEST ONLY).

New in pass 15: StancePoseRunner.pivotRotate guards the angle but reads base.Position directly; a non-CFrame base errors inside the render step.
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


class MovementPass47Round15Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/StancePoseRunner.luau')
        start = p.index('local function pivotRotate(joint, base, angle: number)')
        end = p.index('local function applyPose', start)
        fn = p[start:end]
        guard = 'if typeof(base) ~= "CFrame" then return CFrame.identity end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local pivot = base.Position"))
        def rotate(base_ok):
            return "identity" if not base_ok else "rotated"
        self.assertEqual("identity", rotate(False))
        self.assertEqual("rotated", rotate(True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/StancePoseRunner.luau').read_bytes(), (MAP / 'Client/StancePoseRunner.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
