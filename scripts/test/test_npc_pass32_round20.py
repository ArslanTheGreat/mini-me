"""NPC pass 32 round 20: People.build guards idText trim inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local shirt = cfg.shirt')]
                flat = " ".join(block.split())
                self.assertIn('local okId, idText = pcall(function()', flat, path)
                self.assertIn('local idText = trimmed(cfg.id) or ""', block, path)
                self.assertIn('if not okId or type(idText) ~= "string" then', flat, path)

if __name__ == "__main__":
    unittest.main()
