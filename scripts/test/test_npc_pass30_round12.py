"""NPC pass 30 round 12: DeepWell load guards player.Name warn read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('if not ok or (data ~= nil'):code.index('local p = blank()')]
                flat = " ".join(block.split())
                self.assertIn('local okName, playerName = pcall(function() return player.Name end)', flat, path)
                self.assertIn('tostring(if okName then playerName else "?")', flat, path)

if __name__ == "__main__":
    unittest.main()
