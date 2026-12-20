"""NPC pass 4 round 16: talk close clears the stored last line"""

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


class NpcPass4Round16(unittest.TestCase):
    def test_close_clears_last_line(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            close = code[code.index("if previous and previous.who == model"):code.index("closed += 1")]
            self.assertIn('releaseHold(player, model)', close, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow:SetAttribute("PersonLine", "Hello there.")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester", UserId = 101 }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.Triggered:Fire(player)
local said = marlow:FindFirstChild("HG_LastLine")
want(said ~= nil and said.Value ~= "", "first talk stores the last line")
NOW = 11
prompt.Triggered:Fire(player)
want(#SENT == 2 and #SENT[2].lines == 0, "second press closes")
want(said.Value == "", "close clears the last line, got " .. tostring(said.Value))
print("PASS NPC PASS4 R16")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS4 R16", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R16", out)


if __name__ == "__main__":
    unittest.main()
