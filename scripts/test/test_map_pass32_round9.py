"""Map audit pass 32 round 9: Inventory.equip trusts a bad player or item id (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round9(unittest.TestCase):
    def test_inventory_equip_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.equip('):raw.index('function Inventory.unequip(')]
        self.assertIn('if typeof(player) ~= "Instance" or type(itemId) ~= "string" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" or type(itemId) ~= "string" then'), block.index('if not Inventory.owned(player, itemId) then'), block)
        self.assertIn("return false, 'Bad request.'", block)
        self.assertLess(block.index("return false, 'Bad request.'"), block.index('if not Inventory.owned(player, itemId) then'), block)


if __name__ == "__main__":
    unittest.main()
