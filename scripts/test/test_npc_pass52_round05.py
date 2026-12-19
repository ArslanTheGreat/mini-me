"""NPC pass 52 round 05: TownFolk: a wrong-class or failed TownFolk folder stops boot without indexing nil (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round05(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/TownFolk.luau"), (H.MAP, "Server/TownFolk.luau")):
            s = H.text(base / rel)
            start = H.section(s, "function TownFolk.start()", "-- Pass 27 round 16:")
            self.assertIn("local okFolder, isFolder = pcall(function()", start)
            self.assertIn('return holder:IsA("Folder")', start)
            self.assertIn("if not okFolder or not isFolder then", start)
            self.assertIn("if not holder then", start)
        self.assertEqual(H.text(H.BETA / "server/TownFolk.luau"), H.text(H.MAP / "Server/TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
