"""Map audit pass 40 round 8: AreaLight.spot rejects bad input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/AreaLight.luau"
M = ROOT / "projects/hidden-gems/Server/AreaLight.luau"


class MapPass40Round8(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function spot('):s.index('local function point(', s.index('local function spot('))]
            self.assertIn('if type(name) ~= "string" or typeof(pos) ~= "Vector3" or type(brightness) ~= "number" or type(range) ~= "number" or typeof(colour) ~= "Color3" or (angle ~= nil and type(angle) ~= "number")\n\t\tor pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z\n\t\tor math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge\n\t\tor brightness ~= brightness or math.abs(brightness) == math.huge\n\t\tor range ~= range or math.abs(range) == math.huge\n\t\tor (angle ~= nil and (angle ~= angle or math.abs(angle) == math.huge)) then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if type(name) ~= "string" or typeof(pos) ~= "Vector3" or type(brightness) ~= "number" or type(range) ~= "number" or typeof(colour) ~= "Color3" or (angle ~= nil and type(angle) ~= "number")\n\t\tor pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z\n\t\tor math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge\n\t\tor brightness ~= brightness or math.abs(brightness) == math.huge\n\t\tor range ~= range or math.abs(range) == math.huge\n\t\tor (angle ~= nil and (angle ~= angle or math.abs(angle) == math.huge)) then\n\t\treturn nil\n\tend'), block.index('local p = Instance.new("Part")'), str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
