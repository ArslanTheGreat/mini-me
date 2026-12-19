"""NPC pass 13 round 15: DeepWell.addDust profile branch rejects a negative Wallet.add balance"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round15(unittest.TestCase):

    def test_adddust_negative(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.addDust"):code.index("local function rollRank")]
            self.assertIn('if not ok or added == false or type(balance) ~= "number" or balance ~= balance or math.abs(balance) == math.huge then', block, path)
            self.assertIn("if balance < 0 then", block, path)
            self.assertLess(block.index('if not ok or added == false or type(balance) ~= "number" or balance ~= balance or math.abs(balance) == math.huge then'), block.index("if balance < 0 then"), path)


if __name__ == "__main__":
    unittest.main()
