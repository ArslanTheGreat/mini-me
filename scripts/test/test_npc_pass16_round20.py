"""NPC pass 16 round 20: DeepWell.rollOnce guards an empty or non-table GIRLS"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round20(unittest.TestCase):

    def test_roll_once_girls(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function rollOnce"):code.index("local function beginPaidPull")]
            self.assertIn('local girls = if type(DeepWell.GIRLS) == "table" then DeepWell.GIRLS else {}', block, path)
            self.assertIn("if #girls < 1 then", block, path)
            self.assertIn("local girl = girls[rng:NextInteger(1, #girls)]", block, path)


if __name__ == "__main__":
    unittest.main()
