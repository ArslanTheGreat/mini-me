"""NPC pass 52 round 07: DeepWell: a second start keeps the live remotes and player connections (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round07(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/DeepWell.luau"), (H.MAP, "Server/DeepWell.luau")):
            s = H.text(base / rel)
            self.assertIn("local store = nil\nlocal started = false", s)
            start = H.section(s, "function DeepWell.start()", "-- Pass 13 round 16:")
            self.assertIn("if started then", start)
            self.assertIn("return (DeepWell)", start)
            self.assertIn("started = true", s[s.index("if not (remotes and getState"):])
        self.assertEqual(H.text(H.BETA / "server/DeepWell.luau"), H.text(H.MAP / "Server/DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
