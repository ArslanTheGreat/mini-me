"""Map audit pass 32 round 8: Inventory.applyEffects reads Character on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round8(unittest.TestCase):
    def test_inventory_apply_effects_guard(self) -> None:
        raw = (MAP / "Inventory.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Inventory.applyEffects('):raw.index('function Inventory.equip(')]
        self.assertIn('if typeof(player) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('local character = player.Character'), block)
        self.assertIn('return', block)
        self.assertLess(block.index('return'), block.index('local character = player.Character'), block)


if __name__ == "__main__":
    unittest.main()
