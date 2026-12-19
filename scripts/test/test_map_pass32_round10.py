"""Map audit pass 32 round 10: Inventory.unequip trusts a bad player or slot (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round10(unittest.TestCase):
    def test_inventory_unequip_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.unequip('):raw.index('function Inventory.toggle(')]
        self.assertIn('if typeof(player) ~= "Instance" or type(slot) ~= "string" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" or type(slot) ~= "string" then'), block.index('local p = profile(player)'), block)
        self.assertIn('return false', block)
        self.assertLess(block.index('return false'), block.index('local p = profile(player)'), block)


if __name__ == "__main__":
    unittest.main()
