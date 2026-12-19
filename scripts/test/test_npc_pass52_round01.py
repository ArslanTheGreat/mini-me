"""NPC pass 52 round 01: People: a new walker route drops the old tracked entry for the same model (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


from scripts.test import npc_pass52_helpers as H
class NpcPass52Round01(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/People.luau"), (H.MAP, "Server/People.luau")):
            s = H.text(base / rel)
            block = H.section(s, "function People.walkLoop", "local function animateIdle")
            self.assertIn("-- Pass 52 round 01: drop any old tracked entry for this model before a new route.", block)
            self.assertLess(block.index("untrack(model)"), block.index("table.insert(tracked, entry)"))
        self.assertEqual(H.text(H.BETA / "server/People.luau"), H.text(H.MAP / "Server/People.luau"))


if __name__ == "__main__":
    unittest.main()
