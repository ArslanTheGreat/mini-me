"""Map audit pass 44 round 18: carved sign mark matches the board tilt and face (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round18(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function carvedSign"):s.index("-- ---------------------------------------------------------------- placement")]
            self.assertNotIn("CFrame.new(0, 2.6, 0.18) * CFrame.Angles(0, math.rad(-12), 0)", block, str(p))
            self.assertIn('bx("Sign mark", cf * CFrame.new(0, 2.6, 0.1) * CFrame.Angles(0, math.rad(-12), math.rad(3)) * CFrame.new(0, 0, 0.09), Vector3.new(0.5, 0.5, 0.05), C.core, M.Neon, false)', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
