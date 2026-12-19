"""Map audit pass 30 round 19: ItemVisuals.pickMesh accepts a non-table item (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round19(unittest.TestCase):
    def test_pick_mesh_item_guard(self) -> None:
        for raw in [(MAP / "ItemVisuals.luau").read_text(encoding="utf-8")]:
            block = raw[raw.index('function ItemVisuals.pickMesh('):raw.index('-- A hand-made pick')]
            self.assertIn('if type(item) ~= "table" then', block)
            self.assertLess(block.index('if type(item) ~= "table" then'), block.index('local model = Instance.new'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local model = Instance.new'), block)


if __name__ == "__main__":
    unittest.main()
