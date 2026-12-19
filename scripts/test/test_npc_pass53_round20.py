"""NPC pass 53 round 20: Rowe loop crosses plaza find ground pads (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round20(unittest.TestCase):
    def test_fix(self):
        H.check_round(20)


if __name__ == "__main__":
    unittest.main()
