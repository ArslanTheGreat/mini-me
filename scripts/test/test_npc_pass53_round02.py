"""NPC pass 53 round 02: Sedge look target is inside the solid PlazaWellHead (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round02(unittest.TestCase):
    def test_fix(self):
        H.check_round(2)


if __name__ == "__main__":
    unittest.main()
