"""Map audit pass 28 round 20: FloorPatch.patch reads X on a non-Vector3 point and indexes a non-table made counter (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round20(unittest.TestCase):
    def test_floor_patch_guards(self) -> None:
        for raw in pair("FloorPatch"):
            block = raw[raw.index("local function patch"):raw.index("local function line")]
            self.assertIn('if typeof(at) ~= "Vector3" or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z', block)
            self.assertIn("math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then", block)
            self.assertIn('if typeof(folder) ~= "Instance" or type(made) ~= "table" then', block)
            self.assertIn("return", block)
            self.assertLess(block.index('if typeof(at) ~= "Vector3"'), block.index("hasGround(at, 12, folder)"))


if __name__ == "__main__":
    unittest.main()
