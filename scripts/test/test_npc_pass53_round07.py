"""NPC pass 53 round 07: Rowe loop overlaps the solid Dais footprint (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round07(unittest.TestCase):
    def test_fix(self):
        H.check_round(7)


if __name__ == "__main__":
    unittest.main()
