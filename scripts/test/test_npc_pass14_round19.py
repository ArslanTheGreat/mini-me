"""NPC pass 14 round 19: DeepWell.addDust guards a non-table profile collection"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round19(unittest.TestCase):

    def test_add_dust_collection_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.addDust"):code.index("local function rollRank")]
            self.assertIn('if type(p.collection) ~= "table" then', block, path)
            self.assertIn("p.collection = {}", block, path)
            self.assertIn('local miners = p.collection["miner"]', block, path)
            self.assertLess(block.index("p.collection = {}"), block.index('local miners = p.collection["miner"]'), path)


if __name__ == "__main__":
    unittest.main()
