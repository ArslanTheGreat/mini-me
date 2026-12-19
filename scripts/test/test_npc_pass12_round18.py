"""NPC pass 12 round 18: DeepWell.addDust no-profile branch validates the Wallet balance"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round18(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.addDust"):code.index("local function rollRank")]
            self.assertIn('if ok and added ~= false and type(balance) == "number" and balance == balance and math.abs(balance) ~= math.huge and balance >= 0 then', block, path)
            self.assertNotIn('if ok and type(balance) == "number" then', block, path)


if __name__ == "__main__":
    unittest.main()
