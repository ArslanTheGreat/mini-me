"""World pass 13 round 15: PhotoHelper.shoot rejects a target with no finite position.

Fresh fault: shoot read target.Position and used it in camera math and raycasts with no finite
check, so a NaN or infinite part position produced a bad camera CFrame.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoHelper.luau"


class T(unittest.TestCase):
    def test_shoot_requires_finite_target_position(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function shoot(name, distance, height, angle)"):s.index("local dirFlat")]
            guard = "if typeof(tp) ~= \"Vector3\" or tp.X ~= tp.X or tp.Y ~= tp.Y or tp.Z ~= tp.Z or math.abs(tp.X) == math.huge or math.abs(tp.Y) == math.huge or math.abs(tp.Z) == math.huge then"
            self.assertIn("local tp = target.Position", block, str(p))
            self.assertIn(guard, block, str(p))
            self.assertIn('print("[Shot] target has no finite position")', block, str(p))
            self.assertLess(block.index("local tp = target.Position"), block.index(guard), str(p))
            self.assertLess(block.index(guard), s.index("local dirFlat"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
