"""NPC pass 52 round 06: DeepWell: zero-player control invokes refuse Pull, Seed and State without a nil player (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round06(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/DeepWell.luau"), (H.MAP, "Server/DeepWell.luau")):
            s = H.text(base / rel)
            block = H.section(s, "control.OnInvoke = function(action, player)", "if not okInvoke then")
            self.assertIn("local who = player", block)
            self.assertIn('if action == "Pull" and not who then', block)
            self.assertIn('return "ok=false reason=no player shards=nil"', block)
            self.assertIn('if action == "Seed" and not who then', block)
            self.assertIn('if action == "State" and not who then', block)
            self.assertNotIn('local who = player or game:GetService("Players"):GetPlayers()[1]', block)
        self.assertEqual(H.text(H.BETA / "server/DeepWell.luau"), H.text(H.MAP / "Server/DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
