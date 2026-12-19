"""NPC pass 40 round 11: People.place guards the fallback look vector inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function place'):code.index('local function untrack')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() look = Vector3.new(0, 0, -1) end)', flat, path)
                self.assertIn('look = Vector3.new(0, 0, -1)', block, path)
                self.assertIn('if not look or not finite(look.X)', block, path)


if __name__ == "__main__":
    unittest.main()
