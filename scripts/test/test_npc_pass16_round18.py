"""NPC pass 16 round 18: DeepWell.beginPaidPull sanitizes a corrupt nextPullAt entry"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round18(unittest.TestCase):

    def test_begin_pull_readyat(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function beginPaidPull"):code.index("local function endPaidPull")]
            self.assertIn("local readyAt = nextPullAt[player]", block, path)
            self.assertIn('if type(readyAt) ~= "number" or readyAt ~= readyAt or math.abs(readyAt) == math.huge then', block, path)
            self.assertIn("readyAt = 0", block, path)


if __name__ == "__main__":
    unittest.main()
