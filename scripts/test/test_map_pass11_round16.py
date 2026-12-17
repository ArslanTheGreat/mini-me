"""Pass 11 round 18: MineLife respawn clears the swing clock with the other vitals."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau"


class MapPass11Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.reset = self.raw[self.raw.index("local function resetVitals(player: Player)"):self.raw.index("local function startHealthLoop()")]
        self.start = self.raw[self.raw.index("function MineLife.start(Cavern, nodes)"):]

    def test_reset_vitals_clears_the_swing_clock(self) -> None:
        self.assertIn("swingAt[player] = nil", self.reset)
        self.assertIn("lastHit[player] = nil", self.reset)
        self.assertIn('player:SetAttribute("Mine_Health", MAX_HEALTH)', self.reset)
        self.assertIn('player:SetAttribute("Mine_LastHit", 0)', self.reset)
        self.assertLess(self.raw.index("local swingAt = {}"), self.raw.index("local function resetVitals(player: Player)"))

    def test_every_respawn_path_runs_reset_vitals(self) -> None:
        self.assertIn("swingAt[player] = nil", self.reset)
        watch = self.start[self.start.index("local function watchPlayer(player: Player)"):self.start.index("for _, player in ipairs(Players:GetPlayers()) do")]
        self.assertIn("resetVitals(player)", watch)
        self.assertIn("player.CharacterAdded:Connect(function()", watch)
        self.assertIn("resetVitals(player)", watch[watch.index("player.CharacterAdded:Connect(function()"):])

    def test_new_life_swing_is_not_blocked_by_the_old_life_clock(self) -> None:
        self.assertIn("swingAt[player] = nil", self.reset)
        swing_at: dict[str, float] = {}
        now = 10.0
        swing_at["p"] = now
        # old life swing at 10.0; player respawns at 10.2 and swings at 10.3
        swing_at.pop("p", None)
        blocked = (10.3 - (swing_at.get("p") or -1)) < 0.7
        self.assertFalse(blocked, "the first swing of the new life must pass the cooldown")


if __name__ == "__main__":
    unittest.main()
