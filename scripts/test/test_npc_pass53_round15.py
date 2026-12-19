"""NPC pass 53 round 15: Toby loop segment passes through the solid Brazier (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round15(unittest.TestCase):
    def test_fix(self):
        H.check_round(15)


if __name__ == "__main__":
    unittest.main()
