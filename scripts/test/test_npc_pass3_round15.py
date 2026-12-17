"""NPC pass 3 round 15: NpcTalk sends the current name at trigger time"""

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


class NpcPass3Round15(unittest.TestCase):
    def test_name_read_at_trigger(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertLess(code.index("prompt.Triggered:Connect(function(player)"), code.index("local displayName = nameFor(model)"), path)
            self.assertIn("remote:FireClient(player, displayName, lines)", code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow:SetAttribute("PersonLine", "Hello there.")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
marlow:SetAttribute("PersonName", "Marlow the Elder")
prompt.Triggered:Fire(player)
want(#SENT == 1, "one talk sent")
want(SENT[1].name == "Marlow the Elder", "name must refresh at trigger, got " .. tostring(SENT[1].name))
print("PASS NPC PASS3 R15")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS3 R15", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R15", out)


if __name__ == "__main__":
    unittest.main()
