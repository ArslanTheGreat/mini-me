"""NPC pass 53 round 16: Toby corner floor is a raised 3.3-stud rim (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round16(unittest.TestCase):
    def test_fix(self):
        H.check_round(16)


if __name__ == "__main__":
    unittest.main()
