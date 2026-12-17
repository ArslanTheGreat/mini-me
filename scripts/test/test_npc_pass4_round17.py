"""NPC pass 4 round 17: TalkBox removes repeated lines in one talk"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass4Round17(unittest.TestCase):
    def test_talkbox_dedupe_lines(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local seenLine = {}", code, path)
            self.assertIn("not seenLine[line]", code, path)
        src = H.text(H.BETA / "client" / "TalkBox.luau")
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello.", "Hello.", "Bye." })
want(box.Visible == true, "box opens")
want(box:GetAttribute("TalkText") == "Hello. | Bye.", "duplicate lines are skipped, got " .. tostring(box:GetAttribute("TalkText")))
want(box:GetAttribute("TalkLines") == 2, "line count matches unique lines")
print("PASS NPC PASS4 R17")
"""
        code, out = H.run_luau(H.talkbox_shim(), src, spec, "PASS NPC PASS4 R17", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R17", out)


if __name__ == "__main__":
    unittest.main()
