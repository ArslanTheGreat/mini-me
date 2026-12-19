"""NPC pass 13 round 20: DeepWell.push calls onReady only when it is a function"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round20(unittest.TestCase):

    def test_push_onready_type(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function push"):code.index("function DeepWell.state")]
            self.assertIn("if before < DeepWell.COST and p.dust >= DeepWell.COST and DeepWell.onReady then", block, path)
            self.assertIn("if type(DeepWell.onReady) == \"function\" then", block, path)
            self.assertLess(block.index("if before < DeepWell.COST and p.dust >= DeepWell.COST and DeepWell.onReady then"), block.index("if type(DeepWell.onReady) == \"function\" then"), path)


if __name__ == "__main__":
    unittest.main()
