"""NPC pass 7 round 13: talk sets and clears a walker hold"""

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


class NpcPass7Round13(unittest.TestCase):

    def test_talk_hold_attr(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("NpcTalk.HOLD_SECONDS = 25", code, path)
            self.assertIn('model:SetAttribute("HG_TalkHold", os.clock() + NpcTalk.HOLD_SECONDS)', code, path)
            self.assertIn('model:SetAttribute("HG_TalkHold", nil)', code, path)
            self.assertIn('previous.who:SetAttribute("HG_TalkHold", nil)', code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow.Parent = {}
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.Triggered:Fire(player)
local hold = marlow:GetAttribute("HG_TalkHold")
want(type(hold) == "number" and hold > os.clock(), "talk sets hold into the future, got " .. tostring(hold))
local remote = ReplicatedStorage:FindFirstChild("HG_Talk")
remote.OnServerEvent:Fire(player, "closed")
want(marlow:GetAttribute("HG_TalkHold") == nil, "manual close clears hold")
prompt.Triggered:Fire(player)
want(type(marlow:GetAttribute("HG_TalkHold")) == "number", "reopen sets hold")
prompt.Triggered:Fire(player)
want(marlow:GetAttribute("HG_TalkHold") == nil, "second press clears hold")
print("PASS NPC PASS7 R13")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS7 R13", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R13", out)


if __name__ == "__main__":
    unittest.main()
