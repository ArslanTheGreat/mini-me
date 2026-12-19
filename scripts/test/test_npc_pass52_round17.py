"""NPC pass 52 round 17: TalkBox: missing PlayerGui skips the build instead of parenting to nil (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round17(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "client/TalkBox.luau"), (H.MAP, "Client/TalkBox.luau")):
            s = H.text(base / rel)
            block = H.section(s, "local function build()", "local okScreen = pcall")
            self.assertIn("if not playerGui then", block)
            self.assertIn("return", block)
            self.assertIn("-- Pass 52 round 26: no PlayerGui", block)
        self.assertEqual(H.text(H.BETA / "client/TalkBox.luau"), H.text(H.MAP / "Client/TalkBox.luau"))


if __name__ == "__main__":
    unittest.main()
