"""NPC pass 1 round 20: a wrong-class HG_Talk remote is replaced so talk always works."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round20(unittest.TestCase):
    def test_wrong_class_talk_remote_is_replaced(self) -> None:
        talk = H.text(H.BETA / "server" / "NpcTalk.luau")
        code = H.code_only(talk)
        # Pass 18 source commit a8b8ad584: the existing remote IsA check is guarded inside pcall.
        self.assertIn("local okRemote, isRemote = pcall(function()", code)
        self.assertIn('return remote:IsA("RemoteEvent")', code)
        self.assertIn("if remote and (not okRemote or not isRemote) then", code)
        self.assertIn("remote:Destroy()", code)
        spec = r"""
local stale = newInstance("StringValue")
stale.Name = "HG_Talk"
stale.Parent = ReplicatedStorage
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "townsperson dressed")
local remote = ReplicatedStorage:FindFirstChild("HG_Talk")
want(remote ~= nil and remote:IsA("RemoteEvent"), "wrong-class HG_Talk must be replaced by a RemoteEvent")
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.Triggered:Fire(player)
want(#SENT == 1 and SENT[1].name == "Marlow", "talk works after replacement")
print("PASS NPC PASS1 R20")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, talk, spec, "PASS NPC PASS1 R20", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R20", out)


if __name__ == "__main__":
    unittest.main()
