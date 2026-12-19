"""NPC pass 53 round 13: Toby loop hits solid Clutter queue rail posts (TEST ONLY)."""
import unittest

from scripts.test import npc_pass53_helpers as H


class NpcPass53Round13(unittest.TestCase):
    def test_fix(self):
        H.check_round(13)


if __name__ == "__main__":
    unittest.main()
