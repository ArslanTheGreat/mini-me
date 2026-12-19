"""NPC pass 1 round 19: an existing HG_TalkPrompt is normalized so E/tap works reliably."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round19(unittest.TestCase):
    def test_existing_prompt_is_normalized(self) -> None:
        talk = H.text(H.BETA / "server" / "NpcTalk.luau")
        code = H.code_only(talk)
        # Pass 17 source commit f185fd21: the existing prompt IsA check is guarded inside pcall.
        self.assertIn("local okPrompt, isPrompt = pcall(function()", code)
        self.assertIn("if not okPrompt or not isPrompt then", code)
        self.assertIn("prompt.ActionText = \"Talk\"", code)
        self.assertIn("prompt.HoldDuration = 0", code)
        self.assertIn("prompt.MaxActivationDistance = NpcTalk.REACH", code)
        self.assertIn("prompt.RequiresLineOfSight = false", code)
        self.assertIn("prompt.KeyboardKeyCode = Enum.KeyCode.E", code)
        self.assertIn("prompt.Enabled = true", code)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local prompt = newInstance("ProximityPrompt")
prompt.Name = "HG_TalkPrompt"
prompt.ActionText = "Use"
prompt.ObjectText = "Old Name"
prompt.HoldDuration = 2
prompt.MaxActivationDistance = 3
prompt.RequiresLineOfSight = true
prompt.Enabled = false
prompt.Parent = marlow
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "existing model dressed")
local now = marlow:FindFirstChild("HG_TalkPrompt")
want(now == prompt, "the existing prompt is reused")
want(now.ActionText == "Talk", "ActionText normalized")
want(now.ObjectText == "Villager", "ObjectText generic, got " .. tostring(now.ObjectText))
want(now.HoldDuration == 0, "HoldDuration normalized")
want(now.MaxActivationDistance == 10, "range normalized")
want(now.RequiresLineOfSight == false, "line of sight normalized")
want(now.Enabled == true, "prompt Enabled")
want(now.KeyboardKeyCode.Name == "E", "E key kept")
now.Triggered:Fire(player)
want(#SENT == 1 and SENT[1].name == "Marlow", "normalized prompt still talks")
print("PASS NPC PASS1 R19")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, talk, spec, "PASS NPC PASS1 R19", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R19", out)


if __name__ == "__main__":
    unittest.main()
