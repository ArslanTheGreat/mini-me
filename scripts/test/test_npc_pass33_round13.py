"""NPC pass 33 round 13: NpcTalk.linesFor guards name lower conversion inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.linesFor'):code.index('return { "Morning." }')]
                flat = " ".join(block.split())
                self.assertIn('local okLower, lower = pcall(function() return string.lower(tostring(name or "")) end)', flat, path)
                self.assertIn('if not okLower or type(lower) ~= "string" then lower = "" end', flat, path)

if __name__ == "__main__":
    unittest.main()
