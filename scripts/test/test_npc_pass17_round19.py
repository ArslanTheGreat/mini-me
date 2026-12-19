"""NPC pass 17 round 19: DeepWell.rankAtLeast rejects an unknown rank or floor letter"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round19(unittest.TestCase):

    def test_rank_at_least_unknown_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function rankAtLeast"):code.index("local function rollOnce")]
            self.assertIn("local have = order[rank]", block, path)
            self.assertIn("local want = order[floorLetter]", block, path)
            self.assertIn("if type(have) ~= \"number\" or type(want) ~= \"number\" then", block, path)
            self.assertIn("return false", block, path)
            self.assertIn("return have >= want", block, path)
            self.assertNotIn("return order[rank] >= order[floorLetter]", block, path)


if __name__ == "__main__":
    unittest.main()
