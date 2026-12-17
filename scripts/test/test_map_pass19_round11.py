"""Pass 19 round 11: MiningService.cores trusts profile(player).cores to be a table."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "MiningService.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_cores_coerces_non_table_profile_list(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function MiningService.cores(player)"):source.index("function MiningService.isFull(player)")]
            self.assertIn('if type(list) ~= "table" then', block)
            self.assertIn("local stored = profile(player).cores", block)
            self.assertIn('list = if type(stored) == "table" then stored else {}', block)
            self.assertIn("profile(player).cores = list", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
