"""NPC pass 2 round 13: NpcTalk reuses an existing prompt without normalizing its fields."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round13(unittest.TestCase):
    def test_existing_prompt_is_normalized_and_enabled(self) -> None:
        spec = r"""
local m = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local existing = newInstance("ProximityPrompt")
existing.Name = "HG_TalkPrompt"
existing.Enabled = false
existing.ActionText = "Old"
existing.ObjectText = "Marlow"
existing.HoldDuration = 2
existing.MaxActivationDistance = 3
existing.RequiresLineOfSight = true
existing.KeyboardKeyCode = "X"
existing.Parent = m
WORKSPACE_MODELS = { m }
local dressed = NpcTalk.start()
want(dressed == 1, "one person dressed")
local prompt = m:FindFirstChild("HG_TalkPrompt")
want(prompt == existing, "a proper existing prompt is reused, not re-created")
want(prompt.ActionText == "Talk", "ActionText normalized, got " .. tostring(prompt.ActionText))
want(prompt.ObjectText == "Villager", "ObjectText generic, got " .. tostring(prompt.ObjectText))
want(prompt.HoldDuration == 0, "HoldDuration normalized, got " .. tostring(prompt.HoldDuration))
want(prompt.MaxActivationDistance == 10, "MaxActivationDistance normalized, got " .. tostring(prompt.MaxActivationDistance))
want(prompt.RequiresLineOfSight == false, "RequiresLineOfSight normalized")
want(prompt.Enabled == true, "existing prompt must be enabled")
want(prompt.KeyboardKeyCode ~= nil and prompt.KeyboardKeyCode.Name == "E", "KeyboardKeyCode normalized to E")
print("PASS NPC P2 R13")
"""
        h.run_npctalk(spec, "PASS NPC P2 R13")


if __name__ == "__main__":
    unittest.main()
