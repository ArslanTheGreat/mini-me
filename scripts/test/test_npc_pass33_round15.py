"""NPC pass 33 round 15: People.stand guards untrack call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.stand'):code.index('function People.sit')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() untrack(model) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
