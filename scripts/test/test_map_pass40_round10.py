"""Map audit pass 40 round 10: Chibi.part rejects bad part input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass40Round10(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function part(parent, name, size, colour, cf, shape, material)'):s.index('-- ---------------------------------------------------------------- the face', s.index('local function part(parent, name, size, colour, cf, shape, material)'))]
            self.assertIn('if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or typeof(cf) ~= "CFrame"\n\t\tor (shape ~= nil and typeof(shape) ~= "EnumItem") or (material ~= nil and typeof(material) ~= "EnumItem")\n\t\tor size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z\n\t\tor math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge\n\t\tor cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z\n\t\tor math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or typeof(cf) ~= "CFrame"\n\t\tor (shape ~= nil and typeof(shape) ~= "EnumItem") or (material ~= nil and typeof(material) ~= "EnumItem")\n\t\tor size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z\n\t\tor math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge\n\t\tor cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z\n\t\tor math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then\n\t\treturn nil\n\tend'), block.index('local p = Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
