"""Map audit pass 32 round 7: Inventory.give trusts bad player, item id or count (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round7(unittest.TestCase):
    def test_inventory_give_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.give('):raw.index('local VISUALS =')]
        self.assertIn('if typeof(player) ~= "Instance" or type(itemId) ~= "string" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" or type(itemId) ~= "string" then'), block.index('if not Inventory.def(itemId) then'), block)
        self.assertIn('count = 1', block)
        self.assertLess(block.index('count = 1'), block.index('if not Inventory.def(itemId) then'), block)
        self.assertIn('count = math.floor(count)', block)
        self.assertLess(block.index('count = math.floor(count)'), block.index('if not Inventory.def(itemId) then'), block)


if __name__ == "__main__":
    unittest.main()
