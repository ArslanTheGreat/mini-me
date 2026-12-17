"""NPC pass 1 round 13: hidden Deep Well card girls get no talk prompt."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round13(unittest.TestCase):
    def test_hidden_girls_are_skipped(self) -> None:
        talk = H.text(H.BETA / "server" / "NpcTalk.luau")
        code = H.code_only(talk)
        self.assertIn('string.sub(model.Name, 1, 5) == "Girl_"', code)
        self.assertIn('parent.Name == "DeepWellGirls"', code)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local girl = makeModel("Girl_miner", "Mica Vale", "Mica Vale")
local folder = newInstance("Folder")
folder.Name = "DeepWellGirls"
girl.Parent = folder
WORKSPACE_MODELS = { marlow, girl }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "only the townsperson gets a prompt, got " .. tostring(dressed))
want(marlow:FindFirstChild("HG_TalkPrompt") ~= nil, "Marlow has a prompt")
want(girl:FindFirstChild("HG_TalkPrompt") == nil, "hidden girl must get no prompt")
want(workspace:GetAttribute("HG_TalkPrompts") == 1, "prompt counter is 1")
print("PASS NPC PASS1 R13")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, talk, spec, "PASS NPC PASS1 R13", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R13", out)


if __name__ == "__main__":
    unittest.main()
