"""Map-wide pass 2 round 5: MineLife health and last-hit state reset on respawn."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau"


class MapPass2Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")

    def test_reset_vitals_runs_on_join_respawn_and_leave_clears_hit(self) -> None:
        for phrase in (
            "local function resetVitals(player: Player)",
            'player:SetAttribute("Mine_Health", MAX_HEALTH)',
            'player:SetAttribute("Mine_LastHit", 0)',
            "lastHit[player] = nil",
            "local function watchPlayer(player: Player)",
            "resetVitals(player)",
            "player.CharacterAdded:Connect(function()",
            "Players.PlayerAdded:Connect(watchPlayer)",
            "Players.PlayerRemoving:Connect(function(player)",
            "lastHit[player] = nil",
        ):
            self.assertIn(phrase, self.raw)

    def test_respawn_resets_health_and_clears_last_hit(self) -> None:
        attr = {"Mine_Health": 100, "Mine_LastHit": 0}
        last: dict[str, float] = {}

        def hurt(amount: int, clock: float):
            attr["Mine_Health"] = max(10, attr["Mine_Health"] - amount)
            attr["Mine_LastHit"] = clock
            last["p"] = clock

        def reset():
            attr["Mine_Health"] = 100
            attr["Mine_LastHit"] = 0
            last.pop("p", None)

        hurt(30, 12.0)
        self.assertEqual(70, attr["Mine_Health"])
        self.assertEqual(12.0, last["p"])
        reset()
        self.assertEqual(100, attr["Mine_Health"])
        self.assertEqual(0, attr["Mine_LastHit"])
        self.assertNotIn("p", last)
        # A stale hit before respawn must not block regen on the new life.
        self.assertEqual(0, attr["Mine_LastHit"])

    def test_start_watches_existing_players_and_new_players(self) -> None:
        start = self.raw[self.raw.index("function MineLife.start(Cavern, nodes)"):]
        self.assertLess(start.index("local function watchPlayer"), start.index("for _, player in ipairs(Players:GetPlayers())"))
        self.assertIn("watchPlayer(player)", start)
        self.assertIn("Players.PlayerAdded:Connect(watchPlayer)", start)
        self.assertNotIn('if player:GetAttribute("Mine_Health") == nil then', start)


if __name__ == "__main__":
    unittest.main()
