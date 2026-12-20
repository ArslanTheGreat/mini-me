import unittest
from npc_pass66_helpers import away_return, talkbox


class NpcPass66Round16(unittest.TestCase):
    def test_target4_away_29_seconds_returns_clean_on_npc_return(self):
        src = talkbox()
        self.assertIn("Pass 66 target 4: the away clock lets a long absence expire clean.", src)
        result = away_return(29)
        self.assertFalse(result["expired"])
        self.assertTrue(result["talkable_on_return"])
        self.assertEqual(result["opens"], 2)
        self.assertFalse(result["held_release"])
        self.assertFalse(result["held_gate"])
        self.assertFalse(result["away"])
        self.assertFalse(result["ghost"])
        self.assertFalse(result["stuck"])
        self.assertTrue(result["talk_open"])


if __name__ == "__main__":
    unittest.main()
