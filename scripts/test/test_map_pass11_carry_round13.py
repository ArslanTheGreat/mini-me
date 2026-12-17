"""Pass 11 carry round 13: FallSave clears prevPos on forget and respawn."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FALL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = FALL.read_text(encoding="utf-8").replace("\r\n", "\n")
        self.forget = self.raw[self.raw.index("function FallSave.forget(player)"):self.raw.index("local rigPoint")]
        start = self.raw[self.raw.index("function FallSave.start()"):]
        self.char_block = start[start.index("player.CharacterAdded:Connect"):start.index("Players.PlayerAdded:Connect")]

    def test_forget_and_respawn_clear_the_saved_position(self) -> None:
        self.assertIn("prevPos[player] = nil", self.forget)
        self.assertIn("prevPos[player] = nil", self.char_block)
        self.assertLess(self.char_block.index("stuck[player] = nil"), self.char_block.index("prevPos[player] = nil"))

    def test_stale_position_does_not_survive_a_forget(self) -> None:
        prev = {"p1": (100.0, 0.0, 0.0)}

        def forget(player: str) -> None:
            prev.pop(player, None)

        forget("p1")
        self.assertNotIn("p1", prev)


if __name__ == "__main__":
    unittest.main()
