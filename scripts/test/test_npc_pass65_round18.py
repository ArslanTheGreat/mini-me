import unittest
from npc_pass65_helpers import talkbox, teleport_prompt_cycle


class NpcPass65Round18(unittest.TestCase):
    def test_released_prompt_stays_recorded_while_npc_is_away(self):
        src = talkbox()
        for needle in [
            "-- Pass 65 target 4: keep a held prompt recorded while its NPC is away so it",
            "local valid = prompt ~= nil and prompt.Parent ~= nil and prompt:IsA(\"ProximityPrompt\") and prompt:IsDescendantOf(workspace)",
            "if not valid or prompt.Enabled == true then heldForRelease[prompt] = nil return end",
            "if valid and promptInRange(prompt) and not talkPromptGateBlocked and not otherKeyCooling() and prompt.Enabled == false then prompt.Enabled = true heldForRelease[prompt] = nil end",
        ]:
            self.assertIn(needle, src)
        fixed = teleport_prompt_cycle(True)
        old = teleport_prompt_cycle(False)
        self.assertTrue(fixed["talkable_on_return"])
        self.assertEqual(fixed["opens"], 2)
        self.assertFalse(old["talkable_on_return"])


if __name__ == "__main__":
    unittest.main()
