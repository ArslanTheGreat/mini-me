"""Map audit pass 29 round 16: FloorPatch.patch builds a slab for a bad point, folder or made table (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round16(unittest.TestCase):
    def test_patch_point_folder_made_guard(self) -> None:
        for raw in pair("FloorPatch"):
            block = raw[raw.index("local function patch(at: Vector3, folder, made: { number })"):raw.index("local function line(")]
            self.assertIn('if typeof(at) ~= "Vector3" or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z', block)
            self.assertIn('if typeof(folder) ~= "Instance" or type(made) ~= "table" then', block)
            self.assertLess(block.index('typeof(folder) ~= "Instance"'), block.index("hasGround"), block)

if __name__ == "__main__":
    unittest.main()
