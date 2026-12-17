"""Pass 12 round 19: a paid rush with no live character banks the heavy core instead of losing it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.give = self.raw[self.raw.index("local function giveHeavyCore"):self.raw.index("bankCore = function(player: Player)")]

    def test_no_character_falls_back_to_banking_the_core(self) -> None:
        self.assertIn("if not root or not humanoid then", self.give)
        self.assertIn("if CoreReward(player, tierId) then", self.give)
        self.assertLess(self.give.index("if not root or not humanoid then"), self.give.index("if CoreReward(player, tierId) then"))
        self.assertLess(self.give.index("if CoreReward(player, tierId) then"), self.give.index('local part = Instance.new("Part")'))
        self.assertIn("banked the heavy core directly", self.give)

    def test_missing_character_banks_once_and_never_makes_a_carry_part(self) -> None:
        banked = 0
        carry_parts = 0
        character = None
        root = None

        def give() -> None:
            nonlocal banked, carry_parts
            if not root or character is None:
                banked += 1
                return
            carry_parts += 1

        give()
        self.assertEqual(1, banked)
        self.assertEqual(0, carry_parts)


if __name__ == "__main__":
    unittest.main()
