"""NPC pass 1 round 12: generic Villager prompt, real name revealed only after talking."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round12(unittest.TestCase):
    def test_npctalk_generic_prompt_and_real_name(self) -> None:
        talk = H.text(H.BETA / "server" / "NpcTalk.luau")
        code = H.code_only(talk)
        self.assertIn('NpcTalk.PROMPT = "Villager"', code)
        self.assertIn("prompt.ObjectText = NpcTalk.PROMPT", code)
        self.assertNotIn("prompt.ObjectText = displayNameFor(model)", code)
        self.assertIn("local displayName = nameFor(model)", code)
        self.assertIn("remote:FireClient(player, displayName, lines)", code)
        self.assertIn('model:GetAttribute("PersonName")', code)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "one townsperson dressed, got " .. tostring(dressed))
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
want(prompt ~= nil, "talk prompt created")
want(prompt.ActionText == "Talk", "ActionText Talk")
want(prompt.ObjectText == "Villager", "prompt must be generic Villager, got " .. tostring(prompt.ObjectText))
prompt.Triggered:Fire(player)
want(#SENT == 1, "first press sends lines")
want(SENT[1].name == "Marlow", "box reveals real name, got " .. tostring(SENT[1].name))
want(#SENT[1].lines >= 1, "lines sent")
print("PASS NPC PASS1 R12")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, talk, spec, "PASS NPC PASS1 R12", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R12", out)


if __name__ == "__main__":
    unittest.main()
