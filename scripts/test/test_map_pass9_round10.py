"""Pass 9 round 10: FallSave.start ignores a second start."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function FallSave.start()"):]

    def test_start_guards_before_heartbeat_and_watchers(self) -> None:
        self.assertIn("local started = false", self.raw)
        self.assertIn("if started then\n\t\treturn\n\tend\n\tstarted = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("fixStraySpawns()"))
        self.assertLess(self.start.index("started = true"), self.start.index("RunService.Heartbeat:Connect(step)"))
        self.assertLess(self.raw.index("local started = false"), self.raw.index("function FallSave.start()"))

    def test_start_still_watches_every_player_once(self) -> None:
        self.assertEqual(1, self.start.count("RunService.Heartbeat:Connect(step)"))
        self.assertEqual(1, self.start.count("Players.PlayerAdded:Connect(watchPlayer)"))
        self.assertEqual(1, self.start.count("Players.PlayerRemoving:Connect"))
        self.assertIn("local function watchPlayer(player: Player)", self.start)

    def test_guard_is_before_fix_stray_spawns(self) -> None:
        guard = self.start[self.start.index("if started then"):self.start.index("started = true")]
        self.assertIn("return", guard)
        self.assertNotIn("fixStraySpawns", guard)


if __name__ == "__main__":
    unittest.main()
