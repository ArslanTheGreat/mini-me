"""Pass 9 round 11: a stale FallSave respawn wait does not clear the newest character's state."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function FallSave.start()"):]
        self.char_block = self.start[self.start.index("player.CharacterAdded:Connect"):self.start.index("Players.PlayerAdded:Connect")]

    def test_character_added_captures_the_respawned_character(self) -> None:
        self.assertIn("player.CharacterAdded:Connect(function(char)", self.char_block)
        self.assertIn("task.wait(1)", self.char_block)
        self.assertIn("if player.Character ~= char then\n\t\t\t\treturn\n\t\t\tend", self.char_block)
        self.assertLess(self.char_block.index("task.wait(1)"), self.char_block.index("if player.Character ~= char then"))
        self.assertLess(self.char_block.index("if player.Character ~= char then"), self.char_block.index("last[player] = nil"))

    def test_latest_character_still_clears_last_cool_and_stuck(self) -> None:
        after_guard = self.char_block[self.char_block.index("if player.Character ~= char then"):]
        for phrase in ("last[player] = nil", "cool[player] = nil", "stuck[player] = nil"):
            self.assertIn(phrase, after_guard)
        self.assertIn("stuck[player] = nil", self.char_block)
        self.assertIn("local function watchPlayer(player: Player)", self.start)

    def test_stale_wait_is_simulated_as_a_no_op(self) -> None:
        last = {"p": "new"}
        cool = {"p": 7.0}
        stuck = {"p": {"n": 2, "at": 12.0}}
        current = ["char-2"]
        char = "char-1"
        if current[0] == char:
            last.pop("p", None)
            cool.pop("p", None)
            stuck.pop("p", None)
        self.assertEqual("new", last["p"])
        self.assertEqual(7.0, cool["p"])
        self.assertEqual(2, stuck["p"]["n"])
        char = "char-2"
        if current[0] == char:
            last.pop("p", None)
            cool.pop("p", None)
            stuck.pop("p", None)
        for store in (last, cool, stuck):
            self.assertNotIn("p", store)


if __name__ == "__main__":
    unittest.main()
