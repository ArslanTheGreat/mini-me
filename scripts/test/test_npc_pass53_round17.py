"""NPC pass 53 round 17: Toby loop enters Tove 14-stud meet radius (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round17(unittest.TestCase):
    def test_fix(self):
        H.check_round(17)


if __name__ == "__main__":
    unittest.main()
