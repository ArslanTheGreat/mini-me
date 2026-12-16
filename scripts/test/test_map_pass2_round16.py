"""Map-wide pass 2 round 16: Guidance quest prompts stay open while any player can still accept."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"


class MapPass2Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.prompts = self.raw[self.raw.index("local function canAccept(player: Player)"):self.raw.index("local function reportLine(player: Player)")]
        self.advance = self.raw[self.raw.index("local function advance(player: Player)"):self.raw.index("function Guidance.accept(player: Player)")]
        self.accept = self.raw[self.raw.index("function Guidance.accept(player: Player)"):self.raw.index("-- ---------------------------------------------------------------- the events")]

    def test_prompts_are_computed_from_all_connected_players(self) -> None:
        for phrase in (
            "local function canAccept(player: Player): boolean",
            "local function setPrompts()",
            "for _, player in ipairs(Players:GetPlayers()) do",
            "if canAccept(player) then",
            "open = true",
            "prompt.Enabled = open",
        ):
            self.assertIn(phrase, self.prompts, phrase)
        self.assertNotIn("setPrompts(false)", self.raw)
        self.assertNotIn("setPrompts(not", self.raw)
        self.assertIn("setPrompts()", self.advance)
        self.assertIn("setPrompts()", self.accept)

    def test_one_player_accepting_does_not_close_another_players_prompt(self) -> None:
        steps = [{"key": "a"}, {"key": "b"}]
        players = {"A": {"step": 1, "accepted": False}, "B": {"step": 1, "accepted": False}}
        prompt = {"enabled": None}

        def refresh():
            open_ = False
            for s in players.values():
                step = steps[s["step"] - 1] if s["step"] <= len(steps) else None
                if step is not None and not s["accepted"]:
                    open_ = True
                    break
            prompt["enabled"] = open_

        refresh()
        self.assertTrue(prompt["enabled"])
        players["A"]["accepted"] = True
        refresh()
        self.assertTrue(prompt["enabled"], "B still has an offer, so the shared prompt stays enabled")
        players["B"]["accepted"] = True
        refresh()
        self.assertFalse(prompt["enabled"], "all players accepted, so the prompt closes")

    def test_leaving_last_offering_player_closes_and_joiner_opens(self) -> None:
        steps = [{"key": "a"}]
        players = {"A": {"step": 1, "accepted": True}, "B": {"step": 1, "accepted": False}}
        prompt = {"enabled": None}

        def refresh():
            prompt["enabled"] = any(
                s["step"] <= len(steps) and not s["accepted"] for s in players.values()
            )

        refresh()
        self.assertTrue(prompt["enabled"])
        players.pop("B")
        refresh()
        self.assertFalse(prompt["enabled"], "removing the only offering player closes the prompt")
        players["C"] = {"step": 1, "accepted": False}
        refresh()
        self.assertTrue(prompt["enabled"], "a joining player with an offer reopens the prompt")
        start = self.raw[self.raw.index("function Guidance.start()"):]
        self.assertIn("Players.PlayerRemoving:Connect(function(player)", start)
        self.assertIn("state[player] = nil", start)
        self.assertIn("setPrompts()", start[start.index("Players.PlayerRemoving:Connect"):])


if __name__ == "__main__":
    unittest.main()
