"""NPC pass 53 round 10: Rowe loop crosses Lune find plinth (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round10(unittest.TestCase):
    def test_fix(self):
        H.check_round(10)


if __name__ == "__main__":
    unittest.main()
