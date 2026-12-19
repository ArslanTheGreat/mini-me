"""Map audit pass 34 round 15: RusticLook.part writes properties from bad inputs (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round15(unittest.TestCase):
    def test_look_part_guard(self) -> None:
        for raw in pair("RusticLook"):
            block = raw[raw.index('local function part(name, cf, size, colour, material, parent, solid)'):raw.index('-- Ground under a point, ignoring our own decoration and the characters.')]
            self.assertIn('if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(parent) ~= "Instance" or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then', block)
            self.assertLess(block.index('if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(parent) ~= "Instance" or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then'), block.index('local p = Instance.new("Part")'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local p = Instance.new("Part")'), block)


if __name__ == "__main__":
    unittest.main()
