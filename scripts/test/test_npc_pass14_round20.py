"""NPC pass 14 round 20: Guidance.snapshot replaces a corrupt non-table daily slot"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round20(unittest.TestCase):

    def test_snapshot_daily_slot_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function snapshot"):code.index("local function finiteNumber")]
            self.assertIn('if type(slot) == "table" then', block, path)
            self.assertIn("daily[index] = { win = 0, have = 0, paid = false }", block, path)
            self.assertIn("daily[index] = { win = slot.win, have = slot.have, paid = slot.paid }", block, path)


if __name__ == "__main__":
    unittest.main()
