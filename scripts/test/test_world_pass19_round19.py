"""World pass 19 round 19: CuttingHouse.makePart guards its arguments."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/CuttingHouse.luau'
M = ROOT / 'projects/hidden-gems/Server/CuttingHouse.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function makePart(name, cf, size, colour, material, parent)"):s.index("local function safeNumber(value, fallback)")]
            self.assertIn('if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or typeof(material) ~= "EnumItem" or typeof(parent) ~= "Instance" then', body, str(p))
            self.assertIn('return nil', body, str(p))
            self.assertLess(body.index('typeof(parent) ~= "Instance"'), body.index('Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
