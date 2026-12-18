"""Map audit pass 28 round 14: RusticShapes.crownAlreadyThere reads tip.X on a non-Vector3 or non-finite tip (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round14(unittest.TestCase):
    def test_crown_already_there_guards(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index("local function crownAlreadyThere"):raw.index("local function crownSpots")]
            self.assertIn('if typeof(tip) ~= "Vector3" or tip.X ~= tip.X or tip.Y ~= tip.Y or tip.Z ~= tip.Z', block)
            self.assertIn("math.abs(tip.X) == math.huge or math.abs(tip.Y) == math.huge or math.abs(tip.Z) == math.huge then", block)
            self.assertIn('if typeof(trunk) ~= "Instance" or not trunk:IsA("BasePart") then', block)
            self.assertIn("trunk = nil", block)
            self.assertLess(block.index('if typeof(tip) ~= "Vector3"'), block.index("local function nearby"))


if __name__ == "__main__":
    unittest.main()
