"""NPC pass 33 round 02: DeepWell buildPortal guards rim Highlight inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local GIRL_LOOK =')]
                flat = " ".join(block.split())
                self.assertIn('local okRim = pcall(function() local rim = Instance.new("Highlight")', flat, path)
                self.assertIn('rim.Parent = model', flat, path)

if __name__ == "__main__":
    unittest.main()
