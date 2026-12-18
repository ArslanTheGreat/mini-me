"""NPC pass 30 round 14: DeepWell start guards onReady assignment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('pcall(function()\n\t\tDeepWell.onReady = function(player, dust)'):code.index('local okPortal, builtPortal = pcall(buildPortal)')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() DeepWell.onReady = function(player, dust)', flat, path)
                self.assertIn('end)', flat, path)

if __name__ == "__main__":
    unittest.main()
