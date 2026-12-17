"""Pass 9 round 9: Hoverboard.start ignores a second start."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Hoverboard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Board.start()"):]

    def test_start_has_a_guard_before_it_touches_the_remote(self) -> None:
        self.assertIn("local started = false", self.raw)
        self.assertIn("function Board.start()", self.start)
        self.assertIn("if started then\n\t\treturn\n\tend", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index('ReplicatedStorage:FindFirstChild("HGBoard")'))
        self.assertLess(self.start.index('ReplicatedStorage:FindFirstChild("HGBoard")'), self.start.index("started = true"))
        self.assertLess(self.start.index("Players.PlayerRemoving:Connect"), self.start.index("started = true"))
        self.assertLess(self.raw.index("local started = false"), self.raw.index("function Board.start()"))

    def test_start_connects_players_once(self) -> None:
        self.assertEqual(1, self.start.count("Players.PlayerAdded:Connect"))
        self.assertEqual(1, self.start.count("Players.PlayerRemoving:Connect"))
        self.assertIn("dropBoard(player)", self.start)
        self.assertIn("player.CharacterAdded:Connect(function()", self.start)

    def test_guard_returns_without_replacing_the_remote(self) -> None:
        guard = self.start[self.start.index("if started then"):self.start.index('ReplicatedStorage:FindFirstChild("HGBoard")')]
        self.assertIn("return", guard)
        self.assertNotIn("old:Destroy()", guard)


if __name__ == "__main__":
    unittest.main()
