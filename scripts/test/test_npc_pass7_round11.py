"""NPC pass 7 round 11: NpcTalk start keeps last press and close count"""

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


class NpcPass7Round11(unittest.TestCase):

    def test_start_keeps_state(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local last = {}", code, path)
            self.assertIn("local closed = 0", code, path)
            self.assertLess(code.index("local last = {}"), code.index("function NpcTalk.start()"), path)
            self.assertLess(code.index("local closed = 0"), code.index("function NpcTalk.start()"), path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester", UserId = 101 }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.Triggered:Fire(player)
NpcTalk.start()
NOW = 11
prompt.Triggered:Fire(player)
want(#SENT == 2 and #SENT[2].lines == 0, "second press after re-start still closes, got " .. tostring(#SENT[2] and #SENT[2].lines))
want(workspace:GetAttribute("HG_TalkClosed") == 1, "close counted once, got " .. tostring(workspace:GetAttribute("HG_TalkClosed")))
NpcTalk.start()
want(workspace:GetAttribute("HG_TalkClosed") == 1, "re-start keeps close count, got " .. tostring(workspace:GetAttribute("HG_TalkClosed")))
print("PASS NPC PASS7 R11")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS7 R11", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R11", out)


if __name__ == "__main__":
    unittest.main()
