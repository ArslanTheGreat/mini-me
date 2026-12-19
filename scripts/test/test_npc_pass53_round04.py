"""NPC pass 53 round 04: Nell seat is inside the solid Forge_Mass (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round04(unittest.TestCase):
    def test_fix(self):
        H.check_round(4)


if __name__ == "__main__":
    unittest.main()
