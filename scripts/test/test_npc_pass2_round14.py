"""NPC pass 2 round 14: NpcTalk.nameFor accepts blank names and can return an empty string."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round14(unittest.TestCase):
    def test_blank_name_falls_back_to_display_name_or_villager(self) -> None:
        spec = r"""
local blank_attr = makeModel("Person_queue_one", "   ", "Ida")
local empty_attr = makeModel("Person_", nil, "Person_")
WORKSPACE_MODELS = { blank_attr, empty_attr }
NpcTalk.start()
local p1 = blank_attr:FindFirstChild("HG_TalkPrompt")
local p2 = empty_attr:FindFirstChild("HG_TalkPrompt")
want(p1 ~= nil and p2 ~= nil, "both get prompts")
p1.Triggered:Fire({ Name = "TesterA" })
p2.Triggered:Fire({ Name = "TesterB" })
want(#SENT == 2, "both opens sent lines")
want(SENT[1].name == "Ida", "blank PersonName falls back to DisplayName, got " .. tostring(SENT[1].name))
want(SENT[2].name == "Villager", "an empty fallback name becomes Villager, got " .. tostring(SENT[2].name))
print("PASS NPC P2 R14")
"""
        h.run_npctalk(spec, "PASS NPC P2 R14")


if __name__ == "__main__":
    unittest.main()
