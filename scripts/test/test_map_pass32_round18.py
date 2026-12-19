"""Map audit pass 32 round 18: Wallet.summary calls ensure on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round18(unittest.TestCase):
    def test_wallet_summary_guard(self) -> None:
        for raw in pair("Wallet"):
            block = raw[raw.index('function Wallet.summary('):raw.index('return Wallet')]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('local wallet = Wallet.ensure(player)'), block)
            zero = 'return "shards=0 exp=0 lumen=0"' if 'shards=0 exp=0 lumen=0' in block else 'return "shards=0 glimmer=0 lumen=0"'
            self.assertIn(zero, block)
            self.assertLess(block.index(zero), block.index('local wallet = Wallet.ensure(player)'), block)


if __name__ == "__main__":
    unittest.main()
