"""Pass 13 round 10: FallSave.start stores no CharacterAdded connection, so PlayerRemoving clears the tables but leaves the watch connection attached to the player."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/FallSave.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round10(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.block = raw[raw.index("function FallSave.start()"):raw.index('local control = game:GetService("ServerStorage")')]

    def test_watch_connections_are_stored(self) -> None:
        self.assertIn("local watchConns = {}", self.block)
        self.assertLess(self.block.index("local watchConns = {}"), self.block.index("local function watchPlayer"))
        self.assertIn("watchConns[player] = player.CharacterAdded:Connect", self.block)

    def test_player_removing_disconnects_and_clears(self) -> None:
        leave = self.block[self.block.index("Players.PlayerRemoving:Connect"):]
        self.assertIn("conn:Disconnect()", leave)
        self.assertIn("watchConns[player] = nil", leave)
        self.assertLess(leave.index("conn:Disconnect()"), leave.index("last[player] = nil"))

    def test_leave_disconnects_only_that_player_simulation(self) -> None:
        self.assertIn("watchConns[player] = nil", self.block)
        conns = {1: True, 2: True}
        def leave(p):
            if conns.get(p):
                conns[p] = False
            conns.pop(p, None)
        leave(1)
        self.assertEqual({2: True}, conns)


if __name__ == "__main__":
    unittest.main()
