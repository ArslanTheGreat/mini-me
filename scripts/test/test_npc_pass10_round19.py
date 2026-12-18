"""NPC pass 10 round 19: DeepWell.addDust guards the Miner bonus count."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round19(unittest.TestCase):

    def test_miner_bonus_count_guard(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.addDust"):code.index("local function rollRank")]
            self.assertIn('local miners = p.collection["miner"]', block, path)
            self.assertIn("if type(miners) == \"number\" and miners == miners and math.abs(miners) ~= math.huge and miners > 0 then", block, path)
            self.assertNotIn('if (p.collection["miner"] or 0) > 0 then', block, path)


if __name__ == "__main__":
    unittest.main()
