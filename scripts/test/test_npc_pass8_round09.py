"""NPC pass 8 round 09: switching speaker clears the old speaker hold and line"""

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


class NpcPass8Round09(unittest.TestCase):

    def test_switch_speaker_clears_old(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("previous.who ~= model and previous.who.Parent then", code, path)
            self.assertIn("oldSaid.Value = \"\"", code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow.Parent = {}
local bram = makeModel("Person_smith", "Bram", "Bram")
bram.Parent = {}
WORKSPACE_MODELS = { marlow, bram }
local player = { Name = "Tester", UserId = 101 }
NpcTalk.start()
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(marlow:GetAttribute("HG_TalkHold") ~= nil, "first speaker held")
bram:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
local oldSaid = marlow:FindFirstChild("HG_LastLine")
want(oldSaid.Value == "", "switching clears old line, got " .. tostring(oldSaid.Value))
want(marlow:GetAttribute("HG_TalkHold") == nil, "switching clears old hold")
want(bram:GetAttribute("HG_TalkHold") ~= nil, "new speaker held")
want(#SENT == 2 and SENT[2].name == "Bram", "new speaker lines sent")
print("PASS NPC PASS8 R9")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS8 R9", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R9", out)


if __name__ == "__main__":
    unittest.main()
