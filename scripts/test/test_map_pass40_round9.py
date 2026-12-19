"""Map audit pass 40 round 9: AreaLight.point rejects bad pos, brightness, range or colour."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/AreaLight.luau"
M = ROOT / "projects/hidden-gems/Server/AreaLight.luau"


class MapPass40Round9(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function point('):s.index('local function mist(', s.index('local function point('))]
            self.assertIn('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then\n\t\treturn nil\n\tend\n\tif type(brightness) ~= "number" or brightness ~= brightness or math.abs(brightness) == math.huge or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge or typeof(colour) ~= "Color3" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then\n\t\treturn nil\n\tend\n\tif type(brightness) ~= "number" or brightness ~= brightness or math.abs(brightness) == math.huge or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge or typeof(colour) ~= "Color3" then\n\t\treturn nil\n\tend'), block.index('local l = host:FindFirstChild("AreaPool")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
