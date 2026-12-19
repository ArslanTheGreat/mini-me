"""NPC pass 40 round 11: People.stand guards the idle tracked insert inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.stand'):code.index('function People.sit')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(tracked, entry) end)', flat, path)
                self.assertIn('untrack(model)', flat, path)
                self.assertIn('table.insert(tracked, entry)', block, path)
                self.assertIn('return entry', block, path)


if __name__ == "__main__":
    unittest.main()
