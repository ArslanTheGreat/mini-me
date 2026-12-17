"""Pass 18 round 7: TravelDoors prompts have a 12-stud range and overlap between doors 14 apart."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_prompt_distance_is_six(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("prompt = {"):source.index("cooldown = Warp.CooldownSeconds")]
            self.assertIn("distance = 6", block)
            self.assertNotIn("distance = 12", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
