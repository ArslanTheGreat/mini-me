"""NPC pass 2 round 14: duplicate or wrong-class HG_TalkPrompt children are removed, one prompt kept."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round14(unittest.TestCase):
    def test_extra_talk_prompts_are_destroyed(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("for _, child in ipairs(model:GetChildren()) do", code, path)
            # Pass 17 source commit f185fd21: the child prompt IsA check is guarded inside pcall.
            self.assertIn("local okChild, isChild = pcall(function()", code, path)
            self.assertIn("if okChild and isChild then", code, path)
            self.assertIn("if prompt == nil then", code, path)
            self.assertIn("child:Destroy()", code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local good = newInstance("ProximityPrompt")
good.Name = "HG_TalkPrompt"
good.Parent = marlow
local bad = newInstance("StringValue")
bad.Name = "HG_TalkPrompt"
bad.Parent = marlow
local second = newInstance("ProximityPrompt")
second.Name = "HG_TalkPrompt"
second.Parent = marlow
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "one person dressed")
local count, kept = 0, nil
for _, c in ipairs(marlow:GetChildren()) do
  if c.Name == "HG_TalkPrompt" then count += 1; kept = c end
end
want(count == 1, "exactly one talk prompt kept, got " .. tostring(count))
want(kept ~= nil and kept:IsA("ProximityPrompt"), "kept prompt is a ProximityPrompt")
want(kept == good, "first valid ProximityPrompt is reused")
kept.Triggered:Fire(player)
want(#SENT == 1 and SENT[1].name == "Marlow", "kept prompt still talks")
print("PASS NPC PASS2 R14")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS2 R14", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R14", out)


if __name__ == "__main__":
    unittest.main()
