"""NPC pass 40 round 09: People.build guards the line slash cleanup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() one = string.gsub(one, "/", "-") end)', flat, path)
                self.assertIn('one = string.gsub(one, "/", "-")', block, path)
                self.assertIn('if one ~= "" then', block, path)


if __name__ == "__main__":
    unittest.main()
