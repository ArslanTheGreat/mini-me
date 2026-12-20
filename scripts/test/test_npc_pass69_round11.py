"""NPC pass 69 round 11: TalkBox long name assertion matches current 18 letter cap."""

import unittest
from npc_pass69_helpers import run_cases, TALKBOX_1


class NpcPass69Round11(unittest.TestCase):
    def test_talkbox_long_name(self):
        result = run_cases(TALKBOX_1)
        self.assertEqual(result["ran"], 1)
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
