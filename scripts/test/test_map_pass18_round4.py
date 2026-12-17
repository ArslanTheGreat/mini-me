"""Pass 18 round 4: a revealed loose core despawns after 60 s instead of giving the player time."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "PhysicalMining.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_core_lifetime_has_180s_floor(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local CORE_MIN_SECONDS = 180", source)
            self.assertIn("local coreSeconds = tonumber(Config.coreSeconds) or CORE_MIN_SECONDS", source)
            self.assertIn("coreSeconds < CORE_MIN_SECONDS", source)
            self.assertIn("task.delay(coreSeconds, function()", source)
            self.assertIn('print(string.format("[Mining] loose core gone after %d s", coreSeconds))', source)
            self.assertNotIn("task.delay(Config.coreSeconds or 60, function()", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
