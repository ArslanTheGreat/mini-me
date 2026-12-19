"""NPC pass 53 round 06: Rowe waypoint sits on the Dais top instead of the street floor (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round06(unittest.TestCase):
    def test_fix(self):
        H.check_round(6)


if __name__ == "__main__":
    unittest.main()
