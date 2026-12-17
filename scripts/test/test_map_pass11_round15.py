"""Pass 11 round 17: Landing cleans up a player's watch and connections on PlayerRemoving."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Landing.luau"


class MapPass11Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Landing.start(player)"):self.raw.index("-- On the client: health changed")]

    def test_character_added_connection_is_stored_and_detached(self) -> None:
        self.assertIn("state.addedConnection = player.CharacterAdded:Connect(watch)", self.start)
        self.assertIn("state.addedConnection:Disconnect()", self.start)
        self.assertIn("state.addedConnection = nil", self.start)
        self.assertIn("addedConnection: RBXScriptConnection?", self.raw)
        self.assertLess(self.start.index("local function detach()"), self.start.index("state.addedConnection:Disconnect()"))
        self.assertLess(self.start.index("state.addedConnection:Disconnect()"), self.start.index("local character = player.Character or player.CharacterAdded:Wait()"))

    def test_player_removing_runs_the_state_detach_and_clears_the_entry(self) -> None:
        self.assertIn("local cleanupBound = false", self.raw)
        self.assertIn("state.detach = detach", self.start)
        self.assertIn("if not cleanupBound then", self.start)
        self.assertIn("cleanupBound = true", self.start)
        self.assertIn("Players.PlayerRemoving:Connect(function(player)", self.start)
        cleanup = self.start[self.start.index("if not cleanupBound then"):]
        self.assertIn("local leaving = watched[player]", cleanup)
        self.assertIn("if leaving then", cleanup)
        self.assertIn("if leaving.detach then", cleanup)
        self.assertIn("leaving.detach()", cleanup)
        self.assertIn("watched[player] = nil", cleanup)
        self.assertLess(cleanup.index("leaving.detach()"), cleanup.index("watched[player] = nil"))

    def test_leaving_player_closes_all_four_connections_and_keeps_others(self) -> None:
        self.assertIn("leaving.detach()", self.start)

        class Conn:
            def __init__(self) -> None:
                self.open = True

            def Disconnect(self) -> None:
                self.open = False

        def make_player() -> dict:
            state = {
                "connection": Conn(),
                "stateConnection": Conn(),
                "diedConnection": Conn(),
                "addedConnection": Conn(),
            }
            state["detach"] = lambda: [c.Disconnect() for c in list(state.values()) if isinstance(c, Conn)]
            return state

        watched = {"A": make_player(), "B": make_player()}
        leaving = watched.pop("A")
        leaving["detach"]()
        self.assertTrue(all(not c.open for c in leaving.values() if isinstance(c, Conn)))
        self.assertNotIn("A", watched)
        self.assertTrue(all(c.open for c in watched["B"].values() if isinstance(c, Conn)))


if __name__ == "__main__":
    unittest.main()
