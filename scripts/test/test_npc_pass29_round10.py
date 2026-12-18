"""NPC pass 29 round 10: People build guards faceOn call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() faceOn(head, accent or hair or shirt, hair or accent or shirt, faceStyle) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
