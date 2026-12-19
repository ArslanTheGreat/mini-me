"""NPC pass 52 round 08: DeepWell: PlayerRemoving saves in pcall and always clears the leaving player tables (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round08(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/DeepWell.luau"), (H.MAP, "Server/DeepWell.luau")):
            s = H.text(base / rel)
            block = H.section(s, "Players.PlayerRemoving:Connect(function(player)", "-- Pass 29 round 20:")
            self.assertIn("pcall(function()\n\t\t\tsaveProfile(player)\n\t\tend)", block)
            self.assertIn("profiles[player] = nil", block)
            self.assertIn("unsafe[player] = nil", block)
            self.assertIn("busy[player] = nil", block)
            self.assertIn("nextPullAt[player] = nil", block)
            self.assertLess(block.index("saveProfile(player)"), block.index("profiles[player] = nil"))
        self.assertEqual(H.text(H.BETA / "server/DeepWell.luau"), H.text(H.MAP / "Server/DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
