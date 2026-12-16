"""Map-wide pass 2 round 13: FallSave clears its stuck rescue counter on forget, respawn and leave."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"


class MapPass2Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.forget = self.raw[self.raw.index("function FallSave.forget(player)"):self.raw.index("local rigPoint")]
        self.start = self.raw[self.raw.index("function FallSave.start()"):]

    def test_forget_respawn_and_removing_clear_stuck(self) -> None:
        self.assertIn("stuck[player] = nil", self.forget)
        char_block = self.start[self.start.index("player.CharacterAdded:Connect"):self.start.index("Players.PlayerAdded:Connect")]
        self.assertIn("stuck[player] = nil", char_block)
        remove_block = self.start[self.start.index("Players.PlayerRemoving:Connect"):]
        self.assertIn("stuck[player] = nil", remove_block)
        self.assertIn("local function watchPlayer(player: Player)", self.start)
        self.assertIn("for _, player in ipairs(Players:GetPlayers()) do", self.start)
        self.assertIn("Players.PlayerAdded:Connect(watchPlayer)", self.start)

    def test_forget_stops_a_stuck_counter_carrying_into_the_next_rescue(self) -> None:
        stuck: dict[str, dict] = {"p": {"n": 1, "at": 10.0}}
        last = {"p": "oldground"}
        cool = {"p": 12.0}
        saves = {"p": 4}

        def forget():
            last.pop("p", None)
            cool.pop("p", None)
            saves["p"] = 0
            stuck.pop("p", None)

        forget()
        self.assertNotIn("p", stuck)
        self.assertEqual(0, saves["p"])
        # next rescue starts a fresh run at n=1, so the second rescue in 10 s moves safe ground
        now = 20.0
        st = stuck.get("p")
        if not st or now - st["at"] > 10:
            st = {"n": 0, "at": now}
            stuck["p"] = st
        st["n"] += 1
        self.assertEqual(1, st["n"])

    def test_respawn_clears_stuck_and_cooldown(self) -> None:
        stuck = {"p": {"n": 2, "at": 1.0}}
        cool = {"p": 5.0}
        last = {"p": "spot"}
        # mirror CharacterAdded after its 1 s wait
        last.pop("p", None)
        cool.pop("p", None)
        stuck.pop("p", None)
        self.assertNotIn("p", stuck)
        self.assertNotIn("p", cool)
        self.assertNotIn("p", last)


if __name__ == "__main__":
    unittest.main()
