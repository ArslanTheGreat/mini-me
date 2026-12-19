"""NPC pass 17 round 15: Guidance.creatureDown guards a non-table daily list and slot"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round15(unittest.TestCase):

    def test_creature_down_daily_guards(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function Guidance.creatureDown"):code.index("local function sweepCheck")]
            self.assertIn("if type(s.daily) ~= \"table\" then", block, path)
            self.assertIn("s.daily = {}", block, path)
            self.assertIn("local slot = s.daily[2]", block, path)
            self.assertIn("if type(slot) ~= \"table\" then", block, path)
            self.assertIn("s.daily[2] = slot", block, path)
            self.assertNotIn("local slot = s.daily[2]\n\tlocal win", block, path)


if __name__ == "__main__":
    unittest.main()
