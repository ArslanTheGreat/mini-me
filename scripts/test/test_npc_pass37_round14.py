"""NPC pass 37 round 14: People.build guards second malformed cfg warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('if idText == "" then pcall(function() warn("[People] refused a missing or malformed person cfg") end) return nil end', flat, path)


if __name__ == "__main__":
    unittest.main()
