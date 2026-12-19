"""NPC pass 6 round 15: TalkBox finds unique lines past the first three"""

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


class NpcPass6Round15(unittest.TestCase):

    def test_scan_all_lines(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local scan = math.min(#lines, MAX_SCAN)", code, path)
            self.assertIn("for index = 1, scan do", code, path)
            self.assertIn("if #shown >= MAX_LINES then", code, path)
            self.assertIn('type(lines[index]) == "string"', code, path)
            self.assertIn("local seenLine = {}", code, path)
            self.assertIn("not seenLine[line]", code, path)
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello.", "Hello.", "Hello.", "Second." })
want(box:GetAttribute("TalkText") == "Hello. | Second.", "later unique line kept, got " .. tostring(box:GetAttribute("TalkText")))
want(box:GetAttribute("TalkLines") == 2, "line count is unique lines shown")
print("PASS NPC PASS6 R15")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS6 R15", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R15", out)


if __name__ == "__main__":
    unittest.main()
