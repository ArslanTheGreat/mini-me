"""NPC pass 52 round 09: DeepWell: PlayerAdded load is guarded so a bad load cannot throw into dispatch (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round09(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/DeepWell.luau"), (H.MAP, "Server/DeepWell.luau")):
            s = H.text(base / rel)
            block = H.section(s, "Players.PlayerAdded:Connect(function(player)", "end)\n\tend)\n\t-- Pass 27 round 20: guard the PlayerRemoving")
            self.assertIn("pcall(load, player)", block)
            self.assertNotIn("\n\t\tload(player)\n", block)
        self.assertEqual(H.text(H.BETA / "server/DeepWell.luau"), H.text(H.MAP / "Server/DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
