"""NPC pass 24 round 10: People.walkLoop guards the root Anchored write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateIdle')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() root.Anchored = false end)', flat, path)
                self.assertIn('root.Anchored = false', block, path)


if __name__ == "__main__":
    unittest.main()
