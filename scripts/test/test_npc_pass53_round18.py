"""NPC pass 53 round 18: Toby loop enters Pippa 14-stud meet radius (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round18(unittest.TestCase):
    def test_fix(self):
        H.check_round(18)


if __name__ == "__main__":
    unittest.main()
