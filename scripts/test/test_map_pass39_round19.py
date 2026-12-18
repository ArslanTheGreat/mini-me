"""Map audit pass 39 round 19: VaultDress.part rejects bad part input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/VaultDress.luau"
M = ROOT / "projects/hidden-gems/Server/VaultDress.luau"


class MapPass39Round19(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function part(name, cf, size, colour, material, collide)'):s.index('local function seeded', s.index('local function part(name, cf, size, colour, material, collide)'))]
            self.assertIn('if typeof(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3"\n\t\tor (material ~= nil and typeof(material) ~= "EnumItem")\n\t\tor cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z\n\t\tor math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge\n\t\tor size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z\n\t\tor math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if typeof(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3"\n\t\tor (material ~= nil and typeof(material) ~= "EnumItem")\n\t\tor cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z\n\t\tor math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge\n\t\tor size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z\n\t\tor math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then\n\t\treturn nil\n\tend'), block.index('local p = Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
