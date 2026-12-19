"""NPC pass 52 round 20: Guidance: talkDone and accept ignore a nil or non-Instance player (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round20(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/Guidance.luau"), (H.MAP, "Server/Guidance.luau")):
            s = H.text(base / rel)
            talk = H.section(s, "function Guidance.talkDone(player: Player, who: any)", "function Guidance.accept")
            self.assertIn('if typeof(player) ~= "Instance" then', talk)
            self.assertIn("return false", talk)
            accept = H.section(s, "function Guidance.accept(player: Player)", "function Guidance.seamBroke")
            self.assertIn('if typeof(player) ~= "Instance" then', accept)
            self.assertIn("return false", accept)


if __name__ == "__main__":
    unittest.main()
