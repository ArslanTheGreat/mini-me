"""NPC pass 25 round 17: DeepWell.push guards the player DW attribute writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function push'):code.index('function DeepWell.state')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() player:SetAttribute("DW_Shards", p.dust) player:SetAttribute("DW_PityA", p.pityA) player:SetAttribute("DW_PityS", p.pityS) player:SetAttribute("DW_Pulls", p.pulls) end)', flat, path)
                self.assertIn('pcall(function() player:SetAttribute("DW_Collection", table.concat(parts, ",")) end)', flat, path)
                self.assertIn('player:SetAttribute("DW_Shards", p.dust)', block, path)
                self.assertIn('player:SetAttribute("DW_Collection", table.concat(parts, ","))', block, path)


if __name__ == "__main__":
    unittest.main()
