"""Pass 8 round 17: ServerGuard clears death and fix records when a player leaves."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Guard.start()"):]

    def test_player_removing_clears_both_tables(self) -> None:
        self.assertIn("Players.PlayerRemoving:Connect(function(player)", self.start)
        self.assertIn("deaths[player] = nil", self.start)
        self.assertIn("fixes[player] = nil", self.start)

    def test_cleanup_is_connected_once_inside_start(self) -> None:
        self.assertEqual(1, self.raw.count("Players.PlayerRemoving:Connect("))
        self.assertLess(self.start.index("started = true"), self.start.index("Players.PlayerRemoving:Connect("))
        self.assertLess(self.start.index("Players.PlayerRemoving:Connect("), self.start.index("Guard.fixSpawns()"))

    def test_death_tracking_still_uses_the_same_tables(self) -> None:
        self.assertEqual(1, self.raw.count("local deaths = {}"))
        self.assertEqual(1, self.raw.count("local fixes = {}"))
        self.assertIn("return { deaths = (deaths[player] or {}).n or 0, fixes = fixes[player] or 0 }", self.raw)


if __name__ == "__main__":
    unittest.main()
