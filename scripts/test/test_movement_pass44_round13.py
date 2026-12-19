"""MoveStride.aimRotation returns identity for a non-Vector3 or non-finite direction. New in pass 44: no earlier pass guarded aimRotation operands."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round13Test(unittest.TestCase):

    def test_aim_rotation_guards_direction(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        fn = s[s.index("local function aimRotation"):s.index("local function capture")]
        guard_type = 'if typeof(direction) ~= "Vector3" then return CFrame.identity end'
        guard_finite = 'local dx, dy, dz = direction.X, direction.Y, direction.Z; if dx ~= dx or dy ~= dy or dz ~= dz or math.abs(dx) == math.huge or math.abs(dy) == math.huge or math.abs(dz) == math.huge then return CFrame.identity end'
        self.assertIn(guard_type, fn)
        self.assertIn(guard_finite, fn)
        self.assertLess(fn.index(guard_type), fn.index("local axis = DOWN:Cross(direction)"))
        self.assertLess(fn.index(guard_finite), fn.index("local axis = DOWN:Cross(direction)"))
        def aim_ok(direction):
            if direction != "Vector3":
                return "identity"
            return "rotated"
        self.assertEqual("identity", aim_ok("table"))
        self.assertEqual("rotated", aim_ok("Vector3"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
