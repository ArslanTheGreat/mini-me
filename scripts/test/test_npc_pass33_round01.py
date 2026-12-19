"""NPC pass 33 round 01: DeepWell buildPortal guards model creation and name inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local centre = DeepWell.PORTAL')]
                flat = " ".join(block.split())
                self.assertIn('local okModel, model = pcall(function() return Instance.new("Model") end)', flat, path)
                self.assertIn('if not okModel or not model then return nil end', flat, path)
                self.assertIn('pcall(function() model.Name = "DeepWellPortal" end)', flat, path)

if __name__ == "__main__":
    unittest.main()
