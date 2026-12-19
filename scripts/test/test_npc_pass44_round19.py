"""NPC pass 44 round 19: DeepWell.rollOnce guards the pull and pity counter increments inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() p.pulls += 1 p.pityA += 1 p.pityS += 1 end)', flat, path)
                self.assertIn('p.pulls += 1', block, path)
                self.assertIn('p.pityA += 1', block, path)
                self.assertIn('p.pityS += 1', block, path)
                self.assertIn('local pityBefore = { A = p.pityA, S = p.pityS }', block, path)


if __name__ == "__main__":
    unittest.main()
