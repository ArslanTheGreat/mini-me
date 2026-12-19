"""NPC pass 11 round 20: DeepWell.addDust validates the balance returned by Wallet.add."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round20(unittest.TestCase):

    def test_add_dust_balance_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            add = code[code.index("function DeepWell.addDust"):code.index("local function rollRank")]
            self.assertIn('if not ok or added == false or type(balance) ~= "number" or balance ~= balance or math.abs(balance) == math.huge then', add, path)
            self.assertIn("return p.dust", add, path)
            self.assertNotIn("if not ok then", add, path)


if __name__ == "__main__":
    unittest.main()
