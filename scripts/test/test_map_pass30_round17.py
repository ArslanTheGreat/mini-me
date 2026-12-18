"""Map audit pass 30 round 17: ItemVisuals.board reads item.mesh on a non-table item (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round17(unittest.TestCase):
    def test_board_item_guard(self) -> None:
        for raw in [(MAP / "ItemVisuals.luau").read_text(encoding="utf-8")]:
            block = raw[raw.index('function ItemVisuals.board('):raw.index('function ItemVisuals.attachBoard(')]
            self.assertIn('if type(item) ~= "table" then', block)
            self.assertLess(block.index('if type(item) ~= "table" then'), block.index('if item and item.mesh then'), block)
            self.assertIn('item = nil', block)
            self.assertLess(block.index('item = nil'), block.index('if item and item.mesh then'), block)


if __name__ == "__main__":
    unittest.main()
