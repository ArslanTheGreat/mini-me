"""NPC pass 28 round 09: NpcTalk isCastNpc guards GetPlayerFromCharacter inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('local function isCastNpc(model)'):code.index('local function isPerson(model)')]
                flat = " ".join(block.split())
                self.assertIn('local okPlayer, player = pcall(function() return Players:GetPlayerFromCharacter(model) end)', flat, path)
                self.assertIn('if not okPlayer then return false end', flat, path)
                self.assertIn('return player == nil', flat, path)

if __name__ == "__main__":
    unittest.main()
