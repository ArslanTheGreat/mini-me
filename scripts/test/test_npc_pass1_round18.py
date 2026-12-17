"""NPC pass 1 round 18: each townsperson speaks their own TownFolk line, not a generic role line."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round18(unittest.TestCase):
    def test_npctalk_uses_person_line(self) -> None:
        talk = H.text(H.BETA / "server" / "NpcTalk.luau")
        code = H.code_only(talk)
        self.assertIn('model:GetAttribute("PersonLine")', code)
        self.assertIn("customLinesFor(model)", code)
        self.assertIn("NpcTalk.linesFor(model.Name, model)", code)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow:SetAttribute("PersonLine", "Tools, lanterns and a fair price in Shards.")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
prompt.Triggered:Fire(player)
want(#SENT == 1, "first press sends lines")
want(SENT[1].lines[1] == "Tools, lanterns and a fair price in Shards.", "own line expected, got " .. tostring(SENT[1].lines[1]))
local fallback = NpcTalk.linesFor("Person_shopkeeper")
want(#fallback >= 1, "role fallback still works")
print("PASS NPC PASS1 R18")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, talk, spec, "PASS NPC PASS1 R18", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R18", out)


if __name__ == "__main__":
    unittest.main()
