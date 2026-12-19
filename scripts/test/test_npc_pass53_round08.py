"""NPC pass 53 round 08: Rowe loop crosses Bess find plinth (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round08(unittest.TestCase):
    def test_fix(self):
        H.check_round(8)


if __name__ == "__main__":
    unittest.main()
