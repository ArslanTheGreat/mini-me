"""Pass 18 round 18: GirlCardsClient keeps only one pending reveal and loses a second card."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.beta_queue = self.beta[self.beta.index("local pendingCards = {}"):self.beta.index("-- ---------------------------------------------------------------- wiring")]
        self.map_queue = self.map[self.map.index("local pendingCards = {}"):self.map.index("-- ---------------------------------------------------------------- wiring")]

    def test_pending_cards_are_a_queue(self) -> None:
        for block in (self.beta_queue, self.map_queue):
            self.assertIn("local pendingCards = {}", block)
            self.assertIn("local function updateChip()", block)
            self.assertIn("table.insert(pendingCards, girlId)", block)
            self.assertIn("local id = table.remove(pendingCards, 1)", block)
            self.assertIn("updateChip()", block)
            self.assertNotIn("local pendingGirl = nil", block)

    def test_reveal_calls_queue_announcement(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("announceCard(girlId)", source)
            self.assertIn('RevealEv.OnClientEvent:Connect', source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
