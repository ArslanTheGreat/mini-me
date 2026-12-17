"""Pass 18 round 8: DeepWellClient findWait loops forever when DeepWellRemotes never appears."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_find_wait_is_bounded_and_returns(self) -> None:
        for source in (self.beta, self.map):
            head = source[:source.index("-- the bible rank colours")]
            self.assertIn("local function findWait(parent: Instance, name: string, tries: number?)", head)
            self.assertIn("for _ = 1, tries or 30 do", head)
            self.assertIn('local remotes = findWait(ReplicatedStorage, "DeepWellRemotes", 30)', head)
            self.assertIn("if not remotes then", head)
            self.assertIn('return "DeepWellClient: no DeepWellRemotes after 30 tries"', head)
            self.assertNotIn("while not found do", head)

    def test_map_keeps_its_layout(self) -> None:
        self.assertNotIn("local function viewportH(): number", self.map)


if __name__ == "__main__":
    unittest.main()
