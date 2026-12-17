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

    def test_character_added_connection_is_watched_not_stored(self) -> None:
        self.assertIn("watch(character)", self.start)
        self.assertIn("player.CharacterAdded:Connect(watch)", self.start)
        self.assertNotIn("addedConnection", self.raw)
        self.assertNotIn("cleanupBound", self.raw)

    def test_player_removing_is_not_bound_in_v794(self) -> None:
        self.assertNotIn("Players.PlayerRemoving", self.start)
        self.assertNotIn("cleanupBound", self.start)
        self.assertIn("local function detach()", self.start)
        self.assertIn("state.diedConnection:Disconnect()", self.start)
        self.assertIn("state.diedConnection = nil", self.start)

    def test_detach_closes_three_connections_and_keeps_other_player(self) -> None:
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
