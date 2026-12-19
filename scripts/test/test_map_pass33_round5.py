"""Map audit pass 33 round 5: DebugProbe.walletSummary reads Wallet summary on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round5(unittest.TestCase):
    def test_debug_wallet_summary_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('local function walletSummary(player)'):raw.index('local function metCount(mod, player)')]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('local ok, mod = pcall'), block)
            self.assertIn('return "wallet ?"', block)
            self.assertLess(block.index('return "wallet ?"'), block.index('local ok, mod = pcall'), block)


if __name__ == "__main__":
    unittest.main()
