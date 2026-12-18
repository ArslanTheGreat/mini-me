"""NPC pass 33 round 04: DeepWell buildPortal guards pulse task.spawn call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local GIRL_LOOK =')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() task.spawn(function()', flat, path)
                self.assertIn('while model.Parent do', flat, path)

if __name__ == "__main__":
    unittest.main()
