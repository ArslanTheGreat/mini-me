"""Pass 17 round 20: GearPanel.findWait loops forever when GearRemotes never appears."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.top = self.beta[self.beta.index("local function findWait"):self.beta.index("local gui = Instance.new")]

    def test_find_wait_is_bounded(self) -> None:
        self.assertIn("local tries = 0", self.top)
        self.assertIn("while not found and tries < 30 do", self.top)
        self.assertIn("tries += 1", self.top)
        self.assertIn("if not found then", self.top)
        self.assertIn('warn("[GearPanel] missing " .. name)', self.top)
        self.assertIn("return nil", self.top)

    def test_missing_remotes_returns_early(self) -> None:
        self.assertIn('local remotes = findWait(ReplicatedStorage, "GearRemotes")', self.top)
        self.assertIn("if not remotes then", self.top)
        self.assertIn('return "GearPanel: no GearRemotes"', self.top)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
