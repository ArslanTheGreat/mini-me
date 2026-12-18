"""NPC pass 33 round 05: DeepWell buildPortal guards pulse colour writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local GIRL_LOOK =')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() face.Color = a:Lerp(b, k) faceLight.Color = a:Lerp(b, k) beam.Color = a:Lerp(b, 1 - k) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
