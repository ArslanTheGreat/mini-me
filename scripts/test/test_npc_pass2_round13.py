"""NPC pass 2 round 13: NpcTalk reads PersonLine when the prompt triggers, so late edits show."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round13(unittest.TestCase):
    def test_lines_read_at_trigger_time(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local lines = NpcTalk.linesFor(model.Name, model)", code, path)
            trig = code[code.index("prompt.Triggered:Connect(function(player)"):code.index("dressed += 1")]
            self.assertIn("local lines = NpcTalk.linesFor(model.Name, model)", trig, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow:SetAttribute("PersonLine", "Old line.")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
marlow:SetAttribute("PersonLine", "Fresh line.")
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.Triggered:Fire(player)
want(#SENT == 1, "one talk sent")
want(SENT[1].lines[1] == "Fresh line.", "trigger must read the current line, got " .. tostring(SENT[1].lines[1]))
print("PASS NPC PASS2 R13")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS2 R13", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R13", out)


if __name__ == "__main__":
    unittest.main()
