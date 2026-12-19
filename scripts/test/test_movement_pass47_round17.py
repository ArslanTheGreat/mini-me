"""Movement audit pass 47 round 17: MoveStride.pivotApply requires CFrame and Vector3 operands (TEST ONLY).

New in pass 17: MoveStride.pivotApply multiplies base, rotation and pivot with no type guard; a bad base or pivot from a stale rig errors in the render loop.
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


class MovementPass47Round17Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/MoveStride.luau')
        start = p.index('local function pivotApply(base, rotation: CFrame, pivot: Vector3)')
        end = p.index('local function aimRotation', start)
        fn = p[start:end]
        guard = 'if typeof(base) ~= "CFrame" or typeof(rotation) ~= "CFrame" or typeof(pivot) ~= "Vector3" then return CFrame.identity end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("return CFrame.new(pivot) * rotation * CFrame.new(-pivot) * base"))
        def apply(base, rotation, pivot):
            if base != "CFrame" or rotation != "CFrame" or pivot != "Vector3":
                return "identity"
            return "applied"
        self.assertEqual("identity", apply("bad", "CFrame", "Vector3"))
        self.assertEqual("applied", apply("CFrame", "CFrame", "Vector3"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/MoveStride.luau').read_bytes(), (MAP / 'Client/MoveStride.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
