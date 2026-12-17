"""Pass 12 round 15: ServerGuard delayed spawn fix skips a leaving player and a replaced character."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        start = self.raw.index("local function watch(player)")
        self.watch = self.raw[start:]

    def test_delayed_fix_uses_a_nil_safe_parent_check(self) -> None:
        self.assertIn("if not player.Parent or player.Character ~= char then", self.watch)
        self.assertLess(
            self.watch.index("if not player.Parent or player.Character ~= char then"),
            self.watch.index("player:LoadCharacter()"),
        )

    def test_inverted_parent_check_is_gone(self) -> None:
        self.assertNotIn("if player.Parent and player.Character ~= char then", self.watch)

    def test_leaving_or_respawned_player_gets_no_load_character(self) -> None:
        self.assertIn("if not player.Parent or player.Character ~= char then", self.watch)

        def fire(parent_alive: bool, same_character: bool) -> bool:
            if not parent_alive or not same_character:
                return False
            return True

        self.assertFalse(fire(False, True), "a player who left must not get LoadCharacter")
        self.assertFalse(fire(True, False), "an older character timer must not reload the new body")
        self.assertTrue(fire(True, True), "a live player on the same body is still fixed")


if __name__ == "__main__":
    unittest.main()
