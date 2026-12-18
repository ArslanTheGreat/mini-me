"""NPC pass 33 round 17: People.stand guards descendant scan inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.stand'):code.index('function People.sit')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() for _, d in ipairs(model:GetDescendants()) do', flat, path)

if __name__ == "__main__":
    unittest.main()
