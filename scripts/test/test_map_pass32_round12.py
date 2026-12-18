"""Map audit pass 32 round 12: Inventory.onPlayerAdded profiles a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round12(unittest.TestCase):
    def test_inventory_on_player_added_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.onPlayerAdded('):raw.index('function Inventory.start()')]
        self.assertIn('if typeof(player) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('local p = profile(player)'), block)
        self.assertIn('return', block)
        self.assertLess(block.index('return'), block.index('local p = profile(player)'), block)


if __name__ == "__main__":
    unittest.main()
