"""Map audit pass 32 round 4: Inventory.owned profiles a bad player or item id (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round4(unittest.TestCase):
    def test_inventory_owned_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.owned('):raw.index('function Inventory.state(')]
        self.assertIn('if typeof(player) ~= "Instance" or type(itemId) ~= "string" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" or type(itemId) ~= "string" then'), block.index('return (profile(player).inventory[itemId] or 0) > 0'), block)
        self.assertIn('return false', block)
        self.assertLess(block.index('return false'), block.index('return (profile(player).inventory[itemId] or 0) > 0'), block)


if __name__ == "__main__":
    unittest.main()
