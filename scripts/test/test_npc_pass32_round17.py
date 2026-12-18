"""NPC pass 32 round 17: NpcTalk customLinesFor guards string.gmatch inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function customLinesFor'):code.index('function NpcTalk.linesFor')]
                flat = " ".join(block.split())
                self.assertIn('local okGmatch, iter = pcall(function() return string.gmatch(raw, "([^/]+)") end)', flat, path)
                self.assertIn('if not okGmatch or not iter then return nil end', flat, path)
                self.assertIn('for piece in iter do', flat, path)

if __name__ == "__main__":
    unittest.main()
