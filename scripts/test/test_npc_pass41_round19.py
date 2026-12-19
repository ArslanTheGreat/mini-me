"""NPC pass 40 round 19: DeepWell.load guards the clean collection store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function load(player: Player)'):code.index('for _, player in ipairs(Players:GetPlayers())')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() p.collection = cleanCollection end)', flat, path)
                self.assertIn('p.collection = cleanCollection', block, path)
                self.assertIn('local cleanCollection = {}', block, path)


if __name__ == "__main__":
    unittest.main()
