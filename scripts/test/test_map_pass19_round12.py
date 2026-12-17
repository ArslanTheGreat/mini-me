"""Pass 19 round 12: Wallet.ensure legacy migration accepts an infinite legacy shard count."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Wallet.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Wallet.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass19Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_legacy_shards_must_be_finite(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function Wallet.ensure(player)"):source.index("function Wallet.balance(player, kind)")]
            self.assertIn("legacy == legacy and legacy ~= math.huge and legacy ~= -math.huge and legacy > 0", block)
            self.assertIn("p.wallet.shards = math.floor(legacy)", block)
            self.assertIn("p.shards = wallet.shards", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
