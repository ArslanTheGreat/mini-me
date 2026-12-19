"""Map audit pass 32 round 13: Wallet.ensure profiles a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round13(unittest.TestCase):
    def test_wallet_ensure_guard(self) -> None:
        for raw in pair("Wallet"):
            block = raw[raw.index('function Wallet.ensure('):raw.index('function Wallet.balance(')]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then'), block.index('local p = Save().profile(player)'), block)
            zero = 'return { shards = 0, exp = 0, lumen = 0 }' if 'shards = 0, exp = 0, lumen = 0' in block else 'return { shards = 0, glimmer = 0, lumen = 0 }'
            self.assertIn(zero, block)
            self.assertLess(block.index(zero), block.index('local p = Save().profile(player)'), block)


if __name__ == "__main__":
    unittest.main()
