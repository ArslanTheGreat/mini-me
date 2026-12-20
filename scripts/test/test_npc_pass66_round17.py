import unittest
from npc_pass66_helpers import away_expire, talkbox


class NpcPass66Round17(unittest.TestCase):
    def test_target4_away_30_seconds_expires_clean_with_no_ghost_or_stuck_hold(self):
        src = talkbox()
        for needle in [
            "Pass 66 target 4: after a long absence the record expires clean. Re-enable a",
            "if prompt ~= nil and prompt.Parent ~= nil and prompt:IsA(\"ProximityPrompt\") and prompt:IsDescendantOf(workspace) and prompt.Enabled == false then prompt.Enabled = true end",
        ]:
            self.assertIn(needle, src)
        result = away_expire(30)
        self.assertTrue(result["expired"])
        self.assertTrue(result["enabled"])
        self.assertFalse(result["held_release"])
        self.assertFalse(result["held_gate"])
        self.assertFalse(result["away"])
        self.assertFalse(result["ghost"])
        self.assertFalse(result["stuck"])
        self.assertFalse(result["talk_open"])
        self.assertEqual(result["opens"], 1)


if __name__ == "__main__":
    unittest.main()
