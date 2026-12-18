"""World pass 21 round 16: VaultDress.part guards its arguments."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/VaultDress.luau'
M = ROOT / 'projects/hidden-gems/Server/VaultDress.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function part(name, cf, size, colour, material, collide)"):s.index("local function seeded(x, z)")]
            self.assertIn('if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(folder) ~= "Instance"', body, str(p))
            self.assertIn('return nil', body, str(p))
            self.assertLess(body.index('typeof(folder) ~= "Instance"'), body.index('Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
