"""NPC pass 8 round 10: replaced talk remote is rewired and used by prompts"""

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


class NpcPass8Round10(unittest.TestCase):

    def test_replaced_remote(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local wiredRemote: any = nil", code, path)
            self.assertIn("local activeRemote: any = nil", code, path)
            self.assertIn("wiredRemote ~= nil and wiredRemote ~= remote", code, path)
            self.assertIn("local remote = activeRemote or remote", code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow.Parent = {}
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local old = ReplicatedStorage:FindFirstChild("HG_Talk")
want(old ~= nil and old:IsA("RemoteEvent"), "first remote exists")
old:Destroy()
local fresh = Instance.new("RemoteEvent")
fresh.Name = "HG_Talk"
fresh.Parent = ReplicatedStorage
NpcTalk.start()
local FRESH = {}
fresh.FireClient = function(self, p, name, lines) table.insert(FRESH, { name = name, lines = lines }) end
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#FRESH == 1, "prompt uses replaced remote, got " .. tostring(#FRESH))
local said = marlow:FindFirstChild("HG_LastLine")
want(said ~= nil and said.Value ~= "", "new remote talk stores line")
fresh.OnServerEvent:Fire(player, "closed")
want(said.Value == "", "new remote close wired, got " .. tostring(said.Value))
want(marlow:GetAttribute("HG_TalkHold") == nil, "new remote close clears hold")
print("PASS NPC PASS8 R10")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS8 R10", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R10", out)


if __name__ == "__main__":
    unittest.main()
