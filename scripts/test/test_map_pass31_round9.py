"""Map audit pass 31 round 9: CreatureShells.ownedByPlayer gets player from non-Instance model (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round9(unittest.TestCase):
    def test_owned_by_player_guard(self) -> None:
        raw = (SRC / "CreatureShells.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function ownedByPlayer('):raw.index('local function firstPart(')]
        self.assertIn('if typeof(model) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(model) ~= "Instance" then'), block.index('Players:GetPlayerFromCharacter(model)'), block)
        self.assertIn('return false', block)
        self.assertLess(block.index('return false'), block.index('Players:GetPlayerFromCharacter(model)'), block)


if __name__ == "__main__":
    unittest.main()
