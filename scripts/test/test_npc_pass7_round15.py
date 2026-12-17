"""NPC pass 7 round 15: TalkBox short lines clean trailing punctuation"""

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


class NpcPass7Round15(unittest.TestCase):

    def test_short_punctuation(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            short = code[code.index("local function short"):code.index("local function stopWalk")]
            self.assertIn('local clean = string.gsub(one, "[,;:]+$", "")', short, path)
            self.assertIn('string.match(one, "[%.%!%?]$")', short, path)
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello,", "Wait:", "Fine." })
want(box:GetAttribute("TalkText") == "Hello. | Wait. | Fine.",
  "short lines clean trailing punctuation, got " .. tostring(box:GetAttribute("TalkText")))
print("PASS NPC PASS7 R15")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS7 R15", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R15", out)


if __name__ == "__main__":
    unittest.main()
