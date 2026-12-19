"""NPC pass 19 round 17: TalkBox.say guards the row text writes inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round17(unittest.TestCase):

    def test_say_row_writes_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function TalkBox.say(name, lines)"):code.index("\nbuild()\nplace()")]
            self.assertIn("pcall(function()\n\t\t\trows[index].Text = shown[index] or \"\"\n\t\tend)", block, path)
            self.assertNotIn("\tfor index = 1, MAX_LINES do\n\t\trows[index].Text = shown[index] or \"\"\n\tend", block, path)


if __name__ == "__main__":
    unittest.main()
