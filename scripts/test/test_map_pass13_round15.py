"""Pass 13 round 15: SeamRush.close loops over every player and calls publish for each, while publish already loops over every player, so each close writes every player N times."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamRush.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round15(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.close = raw[raw.index("local function close(reason: string)"):raw.index("function SeamRush.paid(")]

    def test_close_calls_publish_once(self) -> None:
        self.assertEqual(1, self.close.count('publish("", 0, "", false)'))
        self.assertNotIn('for _, player in ipairs(Players:GetPlayers()) do', self.close)

    def test_close_has_no_player_loop_around_publish(self) -> None:
        self.assertNotIn('for _, player in ipairs(Players:GetPlayers()) do\n\t\tpublish("", 0, "", false)\n\tend', self.close)
        self.assertNotIn("Players:GetPlayers()", self.close)

    def test_publish_count_simulation(self) -> None:
        self.assertEqual(1, self.close.count('publish("", 0, "", false)'))
        self.assertNotIn('for _, player in ipairs(Players:GetPlayers()) do', self.close)
        players = [1, 2, 3]
        calls = 0
        def publish_once():
            nonlocal calls
            calls += 1
            return len(players)
        publish_once()
        self.assertEqual(1, calls)


if __name__ == "__main__":
    unittest.main()
