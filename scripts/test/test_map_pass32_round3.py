"""Map audit pass 32 round 3: Inventory.def indexes raw Equipment.items with a non-string id (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round3(unittest.TestCase):
    def test_inventory_def_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.def('):raw.index('function Inventory.owned(')]
        self.assertIn('if type(itemId) ~= "string" then', block)
        self.assertLess(block.index('if type(itemId) ~= "string" then'), block.index('return Equipment.items[itemId]'), block)
        self.assertIn('return nil', block)
        self.assertLess(block.index('return nil'), block.index('return Equipment.items[itemId]'), block)


if __name__ == "__main__":
    unittest.main()
