"""NPC pass 53 round 19: Toby loop enters Mica 14-stud meet radius (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round19(unittest.TestCase):
    def test_fix(self):
        H.check_round(19)


if __name__ == "__main__":
    unittest.main()
