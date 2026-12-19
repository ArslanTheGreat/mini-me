"""Map audit pass 30 round 15: ItemVisuals.meshPart reads a table item and clones under a non-Instance parent (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round15(unittest.TestCase):
    def test_mesh_part_parent_item_guard(self) -> None:
        for raw in [(MAP / "ItemVisuals.luau").read_text(encoding="utf-8")]:
            block = raw[raw.index('local function meshPart('):raw.index('local function weldTo(')]
            self.assertIn('if typeof(parent) ~= "Instance" or type(name) ~= "string" or type(item) ~= "table" then', block)
            self.assertLess(block.index('if typeof(parent) ~= "Instance" or type(name) ~= "string" or type(item) ~= "table" then'), block.index('local source = meshTemplate(item)'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local source = meshTemplate(item)'), block)


if __name__ == "__main__":
    unittest.main()
