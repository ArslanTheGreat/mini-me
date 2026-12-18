"""NPC pass 33 round 07: DeepWell buildGirl guards attribute writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildGirl'):code.index('DeepWell.girls = {}')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() model:SetAttribute("GirlId", girl.id) model:SetAttribute("GirlName", girlName) model:SetAttribute("GirlLine", girlLine) model:SetAttribute("GirlRole", girlRole) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
