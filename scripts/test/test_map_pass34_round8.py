"""Map audit pass 34 round 8: RusticShapes.part writes properties from bad inputs (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round8(unittest.TestCase):
    def test_shapes_part_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index('local function part(name, cf, size, colour, material, transparency)'):raw.index('local function seed(pos)')]
            self.assertIn('if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or (transparency ~= nil and type(transparency) ~= "number") or typeof(folder) ~= "Instance" then', block)
            self.assertLess(block.index('if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or (transparency ~= nil and type(transparency) ~= "number") or typeof(folder) ~= "Instance" then'), block.index('local p = Instance.new("Part")'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local p = Instance.new("Part")'), block)


if __name__ == "__main__":
    unittest.main()
