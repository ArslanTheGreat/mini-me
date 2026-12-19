"""Map audit pass 32 round 6: Inventory.push reads Parent on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round6(unittest.TestCase):
    def test_inventory_push_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.push('):raw.index('function Inventory.give(')]
        self.assertIn('if typeof(player) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('if player.Parent then'), block)
        self.assertIn('return', block)
        self.assertLess(block.index('return'), block.index('if player.Parent then'), block)


if __name__ == "__main__":
    unittest.main()
