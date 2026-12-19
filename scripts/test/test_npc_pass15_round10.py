"""NPC pass 15 round 10: Guidance.snapshot guards a non-table daily list"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round10(unittest.TestCase):

    def test_snapshot_daily_list(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function snapshot"):code.index("local function finiteNumber")]
            self.assertIn('local dailyList = if type(s.daily) == "table" then s.daily else {}', block, path)
            self.assertIn("for index, slot in ipairs(dailyList) do", block, path)


if __name__ == "__main__":
    unittest.main()
