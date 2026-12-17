"""Pass 8 round 9: NpcTalk drops its per-player click memory when the player leaves."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function NpcTalk.start()"):]

    def test_player_removing_clears_the_last_table(self) -> None:
        self.assertIn("Players.PlayerRemoving:Connect(function(player)", self.start)
        self.assertIn("last[player] = nil", self.start)

    def test_cleanup_is_connected_after_last_is_declared_and_before_the_scan(self) -> None:
        last_at = self.start.index("local last = {}")
        cleanup_at = self.start.index("Players.PlayerRemoving:Connect(function(player)")
        scan_at = self.start.index("workspace:GetDescendants()")
        self.assertLess(last_at, cleanup_at)
        self.assertLess(cleanup_at, scan_at)

    def test_click_memory_still_updates_for_live_players(self) -> None:
        self.assertIn("last[player] = { who = model.Name, at = now }", self.start)
        self.assertIn("last[player] = nil\n\t\t\t\t\tremote:FireClient(player, model.Name, {})", self.start)


if __name__ == "__main__":
    unittest.main()
