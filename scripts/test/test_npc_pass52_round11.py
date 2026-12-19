"""NPC pass 52 round 11: DeepWell: Pull remote refuses malformed player and count before any state change (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round11(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/DeepWell.luau"), (H.MAP, "Server/DeepWell.luau")):
            s = H.text(base / rel)
            block = H.section(s, "pull.OnServerInvoke = function(player, count)", "if not okPullInvoke then")
            self.assertIn('typeof(player) ~= "Instance"', block)
            self.assertIn("count ~= 1 and count ~= 10", block)
            self.assertIn('return { ok = false, reason = "bad request" }', block)
            self.assertLess(block.index("bad request"), block.index("DeepWell.pullMany"))
        self.assertEqual(H.text(H.BETA / "server/DeepWell.luau"), H.text(H.MAP / "Server/DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
