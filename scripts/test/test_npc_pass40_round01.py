"""NPC pass 40 round 01: TalkBox.clipChars guards the clip offset read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clipChars'):code.index('local function short')]
                flat = " ".join(block.split())
                self.assertIn('local okStop, stop = pcall(function() local stop = utf8.offset(text, limit + 1) return stop end)', flat, path)
                self.assertIn('if not okStop then stop = nil end', flat, path)
                self.assertIn('local stop = utf8.offset(text, limit + 1)', block, path)
                self.assertIn('if not stop then', block, path)


if __name__ == "__main__":
    unittest.main()
