"""NPC pass 27 round 15: People.build guards the PrimaryPart write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() model.PrimaryPart = root end)', flat, path)
                self.assertIn('model.PrimaryPart = root', block, path)
                self.assertIn('if root and okPrimary and isPrimary then', block, path)


if __name__ == "__main__":
    unittest.main()
