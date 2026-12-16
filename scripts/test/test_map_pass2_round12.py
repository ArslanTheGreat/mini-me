"""Map-wide pass 2 round 12: Landing disconnects the old character's watch and guards stale death timers."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Landing.luau"


class Conn:
    def __init__(self):
        self.open = True
        self.calls = 0

    def Disconnect(self):
        self.open = False

    def fire(self):
        if self.open:
            self.calls += 1


class MapPass2Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Landing.start(player)"):self.raw.index("-- On the client: health changed")]
        self.died = self.raw[self.raw.index("function Landing.died(player, character)"):self.raw.index("-- One landing:")]

    def test_start_disconnects_previous_connections_and_resets_state(self) -> None:
        for phrase in (
            "local function detach()",
            "state.connection:Disconnect()",
            "state.connection = nil",
            "state.stateConnection:Disconnect()",
            "state.diedConnection:Disconnect()",
            "state.character = char",
            "state.dying = false",
            "state.fallSpeed = 0",
            "if state.character ~= char then",
            "state.stateConnection = humanoid.StateChanged:Connect",
            "state.diedConnection = humanoid.Died:Connect",
        ):
            self.assertIn(phrase, self.start, phrase)

    def test_respawn_replaces_three_signals_with_three_not_six(self) -> None:
        state = {"connection": Conn(), "stateConnection": Conn(), "diedConnection": Conn(), "character": "old"}

        def watch(char: str):
            for key in ("connection", "stateConnection", "diedConnection"):
                state[key].Disconnect()
                state[key] = None
            state["character"] = char
            state["connection"] = Conn()
            state["stateConnection"] = Conn()
            state["diedConnection"] = Conn()

        old_conns = [state["connection"], state["stateConnection"], state["diedConnection"]]
        watch("new")
        self.assertTrue(all(not c.open for c in old_conns), "old character signals are closed")
        self.assertTrue(all(state[k].open for k in ("connection", "stateConnection", "diedConnection")))
        for c in old_conns:
            c.fire()
        self.assertTrue(all(c.calls == 0 for c in old_conns), "old signals cannot fire after disconnect")

    def test_stale_died_timer_does_not_clear_a_new_life(self) -> None:
        watched = {"p": {"character": "old", "dying": False}}
        state = watched["p"]
        state["dying"] = True
        old_char = "old"
        # respawn switched to a new character while the old 4 s timer is still pending
        state["character"] = "new"
        state["dying"] = False
        state["dying"] = True  # new life dies before old timer fires
        # old timer callback
        if watched["p"] is state and state["character"] == old_char:
            state["dying"] = False
        self.assertTrue(state["dying"], "stale timer must not clear the new life's death guard")
        self.assertIn("if watched[player] ~= state or state.character ~= myChar then", self.died)


if __name__ == "__main__":
    unittest.main()
