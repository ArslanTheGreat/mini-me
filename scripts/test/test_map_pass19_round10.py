"""Pass 19 round 10: GirlCompanions findWait loops forever when the card remotes are missing."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_find_wait_is_bounded_and_missing_remotes_returns_early(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function findWait"):source.index('local state = { girls')]
            self.assertIn("local function findWait(parent: Instance, name: string, tries: number?)", block)
            self.assertIn("local limit = tries or 60", block)
            self.assertIn("while not found and n < limit do", block)
            self.assertIn("n += 1", block)
            self.assertIn('local remotes = findWait(ReplicatedStorage, "GirlCardRemotes")', block)
            self.assertIn("if not remotes then", block)
            self.assertIn("return", block)
            self.assertIn('local StateFn = findWait(remotes, "State", 20)', block)
            self.assertIn('local changedEvent = findWait(remotes, "Changed", 20)', block)
            self.assertIn("if not StateFn or not changedEvent then", block)

    def test_early_return_precedes_gui_creation(self) -> None:
        for source in (self.beta, self.map):
            self.assertLess(source.index("if not remotes then"), source.index('folder.Name = "GirlCompanions"'))
            self.assertIn("local cardsOn = true", source)
            self.assertIn("Enum.KeyCode.B", source)

    def test_map_copy_matches(self) -> None:
        # Origin 5a26db06c moved partySlotLimit above its callers in the map copy only; content is identical.
        self.assertEqual(sorted(self.map.splitlines()), sorted(self.beta.splitlines()))


if __name__ == "__main__":
    unittest.main()
