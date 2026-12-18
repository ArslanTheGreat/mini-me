"""NPC pass 14 round 10: NpcTalk.linesFor only chooses a table role line list"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round10(unittest.TestCase):

    def test_role_lines_table_guard(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function NpcTalk.linesFor"):code.index("local function inTownFolk")]
            self.assertIn("local lines = NpcTalk.LINES[role]", block, path)
            self.assertIn('if type(lines) == "table" then', block, path)
            self.assertIn("chosen = lines", block, path)
            self.assertNotIn("if lines then", block, path)


if __name__ == "__main__":
    unittest.main()
