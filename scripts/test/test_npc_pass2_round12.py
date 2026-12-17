"""NPC pass 2 round 12: NpcTalk only prompts real people with PersonName or a TownFolk parent."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round12(unittest.TestCase):
    def test_plain_humanoid_creature_gets_no_prompt(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function inTownFolk", code, path)
            self.assertIn('model:GetAttribute("PersonName") == nil and not inTownFolk(model)', code, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local creature = makeModel("Creature_bat", nil, nil)
WORKSPACE_MODELS = { marlow, creature }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "only the real person gets a prompt, got " .. tostring(dressed))
want(marlow:FindFirstChild("HG_TalkPrompt") ~= nil, "Marlow has a prompt")
want(creature:FindFirstChild("HG_TalkPrompt") == nil, "plain creature must get no prompt")
print("PASS NPC PASS2 R12")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS2 R12", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R12", out)


if __name__ == "__main__":
    unittest.main()
