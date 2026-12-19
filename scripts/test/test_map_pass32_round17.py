"""Map audit pass 32 round 17: Wallet.push calls ensure and SetAttribute on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round17(unittest.TestCase):
    def test_wallet_push_guard(self) -> None:
        for raw in pair("Wallet"):
            block = raw[raw.index('function Wallet.push('):raw.index('-- Pass 3 round 9')]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" or not player:IsA("Player") then'), block.index('local wallet = Wallet.ensure(player)'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('local wallet = Wallet.ensure(player)'), block)


if __name__ == "__main__":
    unittest.main()
