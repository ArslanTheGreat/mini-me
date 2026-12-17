"""NPC pass 2 round 15: Guidance.attach trusts an existing QuestPrompt and never wires/normalizes it."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h
from scripts.test import test_npc_pass1 as p1


class NpcPass2Round15(unittest.TestCase):
    def test_wrong_class_replaced_and_existing_proper_prompt_normalized_and_wired(self) -> None:
        guidance = h.text(h.BETA / "server" / "Guidance.luau")
        attach = guidance[guidance.index("local function attach"):guidance.index("local function bodyOf")]
        self.assertIn("if prompt and not prompt:IsA(\"ProximityPrompt\") then", attach)
        map_guidance = h.text(h.MAP / "Server" / "Guidance.luau")
        map_attach = map_guidance[map_guidance.index("local function attach"):map_guidance.index("local function bodyOf")]
        self.assertEqual(map_attach, attach, "BETA and map quest attach stay in step")
        shim = p1.NPC_SHIM
        shim = shim.replace(
            "  function o:Destroy() end",
            "  function o:Destroy()\n"
            "    local p = rawget(self, \"_parent\")\n"
            "    if p and rawget(p, \"_children\") then\n"
            "      for i, c in ipairs(rawget(p, \"_children\")) do\n"
            "        if c == self then table.remove(rawget(p, \"_children\"), i); break end\n"
            "      end\n"
            "    end\n"
            "    rawset(self, \"_parent\", nil)\n"
            "  end",
        )
        self.assertIn("rawset(self, \"_parent\", nil)", shim)
        shim += "\nlocal prompts = {}\nlocal Guidance = { accepted = 0 }\nfunction Guidance.accept(player) Guidance.accepted += 1 end\n"
        spec = r"""
local inst1 = newInstance("Folder")
local old = newInstance("Folder")
old.Name = "QuestPrompt"
old.Parent = inst1
local p1 = attach(inst1, "Villager")
want(p1 ~= nil, "wrong-class QuestPrompt must be replaced, not block attach")
want(p1:IsA("ProximityPrompt"), "new prompt is a ProximityPrompt")
want(inst1:FindFirstChild("QuestPrompt") == p1, "new prompt replaces old child")
local inst2 = newInstance("Folder")
local ex = newInstance("ProximityPrompt")
ex.Name = "QuestPrompt"
ex.Enabled = false
ex.ActionText = "Old"
ex.ObjectText = "Marlow"
ex.HoldDuration = 2
ex.MaxActivationDistance = 20
ex.RequiresLineOfSight = true
ex.Parent = inst2
local p2 = attach(inst2, "Villager")
want(p2 == ex, "an existing proper prompt is reused")
want(ex.ActionText == "Accept quest" and ex.ObjectText == "Villager", "labels normalized")
want(ex.HoldDuration == 0 and ex.MaxActivationDistance == 9 and ex.RequiresLineOfSight == false and ex.Enabled == false, "prompt properties normalized")
want(#prompts == 2 and prompts[1] == p1 and prompts[2] == p2, "both prompts are in the enable list")
local player = { Name = "Tester" }
p2.Triggered:Fire(player)
want(Guidance.accepted == 1, "existing prompt is wired to Guidance.accept once")
p2.Triggered:Fire(player)
want(Guidance.accepted == 2, "handler fires each trigger")
print("PASS NPC P2 R15")
"""
        h.run_text(shim, attach, spec, "PASS NPC P2 R15")


if __name__ == "__main__":
    unittest.main()
