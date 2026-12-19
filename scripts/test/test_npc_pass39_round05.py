"""NPC pass 38 round 05: NpcTalk.isPerson guards the PlayerFromCharacter check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function isPerson'):code.index('local function titleName')]
                flat = " ".join(block.split())
                self.assertIn('local okPlayer, freeModel = pcall(function() return Players:GetPlayerFromCharacter(model) == nil end)', flat, path)
                self.assertIn('return if okPlayer then freeModel == true else false', flat, path)
                self.assertIn('Players:GetPlayerFromCharacter(model) == nil', block, path)


if __name__ == "__main__":
    unittest.main()
