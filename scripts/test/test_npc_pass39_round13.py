"""NPC pass 38 round 13: People.build guards the line insert inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(lines, one) end)', flat, path)
                self.assertIn('if not seenLine[one] then', flat, path)
                self.assertIn('table.insert(lines, one)', block, path)
                self.assertIn('if #lines >= 12 then', block, path)


if __name__ == "__main__":
    unittest.main()
