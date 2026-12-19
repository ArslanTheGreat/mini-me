"""NPC pass 53 round 12: Rowe loop enters the 14-stud plaza meet radius (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round12(unittest.TestCase):
    def test_fix(self):
        H.check_round(12)


if __name__ == "__main__":
    unittest.main()
