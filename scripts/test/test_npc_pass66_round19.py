import unittest
from npc_pass66_helpers import talkbox


class NpcPass66Round19(unittest.TestCase):
    def test_target4_pass65_restore_pins_stay_and_away_clock_starts_outside_pcall(self):
        src = talkbox()
        for needle in [
            "if not valid or prompt.Enabled == true then heldForRelease[prompt] = nil return end",
            "if valid and promptInRange(prompt) and not talkPromptGateBlocked and not otherKeyCooling() and prompt.Enabled == false then prompt.Enabled = true heldForRelease[prompt] = nil end",
            "Pass 66 target 4: start the 30 second away clock only while out of range.",
            "and not promptInRange(prompt) then markPromptAway(prompt) end",
            "if talkInputDown then return end",
            "talkInputDown = false heldForRelease = {} talkPromptAway = {}",
        ]:
            self.assertIn(needle, src)
        self.assertNotIn("prompt.Enabled = false -- Pass 66", src)


if __name__ == "__main__":
    unittest.main()
