"""Pass 19 round 1: TravelDoors async TeleportInitFailed retries restart the count and never reach the cap."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_async_failure_keeps_the_attempt_count_and_caps_at_five(self) -> None:
        for source in (self.beta, self.map):
            handler = source[source.index("TeleportService.TeleportInitFailed:Connect"):source.index("Players.PlayerRemoving:Connect")]
            self.assertIn("local tries = {}", source)
            self.assertIn("local count = (tries[player] or 1) + 1", handler)
            self.assertIn("if count > Cfg.attempts then", handler)
            self.assertIn("stopped after %d attempts, the docs' cap", handler)
            self.assertIn("attempt(player, door, count, options, token)", handler)
            self.assertNotIn("attempt(player, door, 2, options, token)", handler)
            self.assertLess(handler.index("local count = (tries[player] or 1) + 1"), handler.index("attempt(player, door, count, options, token)"))

    def test_attempt_records_and_finish_clears_the_count(self) -> None:
        for source in (self.beta, self.map):
            finish = source[source.index("local function finish("):source.index("local attempt")]
            self.assertIn("tries[player] = nil", finish)
            attempt = source[source.index("function attempt(player: Player"):source.index("local function travel")]
            self.assertIn("tries[player] = count", attempt)
            removing = source[source.index("Players.PlayerRemoving:Connect"):source.index("if layout.arrival")]
            self.assertIn("tries[player] = nil", removing)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
