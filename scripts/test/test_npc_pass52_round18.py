"""NPC pass 52 round 18: Guidance: join and leave callbacks are pcall guarded and leaving always clears state (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round18(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/Guidance.luau"), (H.MAP, "Server/Guidance.luau")):
            s = H.text(base / rel)
            block = H.section(s, "Players.PlayerAdded:Connect(function(player)", "for _, player in ipairs(Players:GetPlayers())")
            self.assertIn("-- Pass 52 round 21", block)
            self.assertIn("pcall(function()", block)
            self.assertIn("pcall(setPrompts)", block)
            add = block[:block.index("Players.PlayerRemoving")]
            rm = block[block.index("Players.PlayerRemoving"):]
            self.assertIn("record(player)", add)
            self.assertIn("publish(player)", add)
            self.assertIn("state[player] = nil", rm)
            self.assertIn("loaded[player] = nil", rm)
            self.assertIn("retryAt[player] = nil", rm)
            self.assertLess(rm.index("retryAt[player] = nil"), rm.index("pcall(setPrompts)"))


if __name__ == "__main__":
    unittest.main()
