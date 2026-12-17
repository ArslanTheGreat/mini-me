"""Pass 19 round 4: BlockyBody classicAssetOk indexes verifiedAssets with a NaN or infinite id."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "BlockyBody.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "BlockyBody.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_asset_id_is_a_finite_whole_number(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function classicAssetOk(assetId, assetType)"):source.index("local ok, info = pcall")]
            self.assertIn('type(assetId) ~= "number" or assetId <= 0', block)
            self.assertIn("assetId ~= assetId", block)
            self.assertIn("assetId == math.huge", block)
            self.assertIn("assetId == -math.huge", block)
            self.assertIn("assetId ~= math.floor(assetId)", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
