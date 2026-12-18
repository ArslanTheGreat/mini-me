"""NPC pass 30 round 11: DeepWell load guards push(player) call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('profiles[player] = p'):code.index('for _, player in ipairs(Players:GetPlayers())')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() push(player) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
