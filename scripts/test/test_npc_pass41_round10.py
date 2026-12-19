"""NPC pass 40 round 10: People.place guards the foot offset inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function place'):code.index('local function untrack')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() offset = rootY - feetY end)', flat, path)
                self.assertIn('offset = rootY - feetY', block, path)
                self.assertIn('if finite(feetY) and finite(rootY) then', block, path)


if __name__ == "__main__":
    unittest.main()
