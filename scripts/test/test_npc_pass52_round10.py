"""NPC pass 52 round 10: DeepWell: Shared, Config, Wallet and People waits are bounded with quiet fallbacks (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round10(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/DeepWell.luau"), (H.MAP, "Server/DeepWell.luau")):
            s = H.text(base / rel)
            self.assertIn('local Shared = ReplicatedStorage:WaitForChild("Shared", 10)', s)
            self.assertIn('Shared:WaitForChild("Config", 5)', s)
            self.assertIn("local Economy = if Config and type(Config.economy) == \"table\" then Config.economy else {", s)
            self.assertNotIn('local Shared = ReplicatedStorage:WaitForChild("Shared")', s)
            self.assertIn('script.Parent:WaitForChild("Wallet", 5)', s)
            self.assertIn('script.Parent:WaitForChild("People", 5)', s)
            self.assertIn("local People = if PeopleModule then require(PeopleModule) else nil", s)
            self.assertNotIn('local People = require(script.Parent:WaitForChild("People"))', s)
        self.assertEqual(H.text(H.BETA / "server/DeepWell.luau"), H.text(H.MAP / "Server/DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
