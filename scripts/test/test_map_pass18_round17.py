"""Pass 18 round 17: SeamRush freeSpot only checks the old BETA_Nodes folder and can overlap seams."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_free_spot_avoids_all_shared_seams(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function freeSpot("):source.index("-- ---------------------------------------------------------------- the announcement")]
            self.assertIn("Seams.models()", block)
            self.assertIn('WaitForChild("Shared"):WaitForChild("Seams")', block)
            self.assertIn("for _, m in ipairs(models) do", block)
            self.assertIn("table.insert(others, m:GetPivot().Position)", block)
            self.assertLess(block.index("Seams.models()"), block.index("for _ = 1, 24 do"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
