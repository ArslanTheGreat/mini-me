"""NPC pass 16 round 15: Guidance.seamBroke guards a non-table daily slot"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round15(unittest.TestCase):

    def test_seam_broke_slot(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function Guidance.seamBroke"):code.index("function Guidance.coreTaken")]
            self.assertIn('if type(s.daily) ~= "table" then', block, path)
            self.assertIn("local slot = s.daily[index]", block, path)
            self.assertIn('if type(slot) ~= "table" then', block, path)


if __name__ == "__main__":
    unittest.main()
