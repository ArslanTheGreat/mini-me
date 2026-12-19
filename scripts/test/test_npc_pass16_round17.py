"""NPC pass 16 round 17: DeepWell.rollRank guards corrupt RANKS and RATES"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round17(unittest.TestCase):

    def test_roll_rank_rates(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function rollRank"):code.index("local function rankAtLeast")]
            self.assertIn('local ranks = if type(DeepWell.RANKS) == "table" then DeepWell.RANKS else {}', block, path)
            self.assertIn('local rates = if type(DeepWell.RATES) == "table" then DeepWell.RATES else {}', block, path)
            self.assertIn('if type(weight) ~= "number"', block, path)
            self.assertIn("weight = 0", block, path)


if __name__ == "__main__":
    unittest.main()
