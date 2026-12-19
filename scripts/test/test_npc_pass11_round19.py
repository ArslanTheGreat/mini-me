"""NPC pass 11 round 19: DeepWell.walletShards sanitizes a corrupt Wallet balance."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round19(unittest.TestCase):

    def test_wallet_shards_balance_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function walletShards"):code.index("local function push")]
            self.assertIn('if ok and type(balance) == "number" and balance == balance and math.abs(balance) ~= math.huge and balance >= 0 then', block, path)
            self.assertIn("return balance", block, path)
            self.assertNotIn("return if ok then balance else 0", block, path)


if __name__ == "__main__":
    unittest.main()
