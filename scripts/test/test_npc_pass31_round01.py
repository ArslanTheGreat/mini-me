"""NPC pass 31 round 01: TalkBox tooLong guards utf8.len inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function tooLong'):code.index('local function clipChars')]
                flat = " ".join(block.split())
                self.assertIn('local okN, n = pcall(utf8.len, text)', flat, path)
                self.assertIn('if not okN or n == nil then', flat, path)

if __name__ == "__main__":
    unittest.main()
