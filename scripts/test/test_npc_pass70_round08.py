"""NPC pass 70 round 08: DeepWell ready callout does not replay after rejoin."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round08(unittest.TestCase):
    def test_round08(self) -> None:
        src = H.same_copy("DeepWell")
        load = src[src.index("local function load(player: Player)"):src.index("for _, player in ipairs(Players:GetPlayers()) do")]
        self.assertIn("p.lastDust = walletShards(player)", load)
        self.assertLess(load.index("p.lastDust = walletShards(player)"), load.index("push(player)"))
        self.assertEqual(H.ready_rejoin_model(False)["fired"], 1)
        self.assertEqual(H.ready_rejoin_model(True)["fired"], 0)

if __name__ == "__main__":
    unittest.main()
