"""NPC pass 40 round 18: DeepWell.load guards the stored profile fields inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function load(player: Player)'):code.index('for _, player in ipairs(Players:GetPlayers())')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() p.dust = storedNumber(data.dust) p.pityA = storedNumber(data.pityA) p.pityS = storedNumber(data.pityS) p.pulls = storedNumber(data.pulls) p.refundOwed = storedNumber(data.refundOwed) end)', flat, path)
                self.assertIn('p.dust = storedNumber(data.dust)', block, path)
                self.assertIn('p.refundOwed = storedNumber(data.refundOwed)', block, path)
                self.assertIn('if type(data) == "table" then', block, path)


if __name__ == "__main__":
    unittest.main()
