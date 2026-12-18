"""Map audit pass 30 round 2: ToyPalette.step divides a non-Vector3 position and non-Color3 colours (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round2(unittest.TestCase):
    def test_step_vector_colour_guard(self) -> None:
        for raw in pair("ToyPalette"):
            block = raw[raw.index('local function step('):raw.index('local function classify(')]
            self.assertIn('if typeof(a) ~= "Color3" or typeof(b) ~= "Color3" then', block)
            self.assertLess(block.index('if typeof(a) ~= "Color3" or typeof(b) ~= "Color3" then'), block.index('local key = math.floor(pos.X / 9)'), block)
            self.assertIn('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then', block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then'), block.index('local key = math.floor(pos.X / 9)'), block)


if __name__ == "__main__":
    unittest.main()
