"""NPC pass 17 round 16: Guidance.sweepCheck guards a non-table daily slot"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round16(unittest.TestCase):

    def test_sweep_check_daily_slot_guard(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function sweepCheck"):code.index("local function payDaily")]
            self.assertIn("if type(s.daily) ~= \"table\" then", block, path)
            self.assertIn("s.daily = {}", block, path)
            self.assertIn("local slot = s.daily[3]", block, path)
            self.assertIn("if type(slot) ~= \"table\" then", block, path)
            self.assertIn("s.daily[3] = slot", block, path)


if __name__ == "__main__":
    unittest.main()
