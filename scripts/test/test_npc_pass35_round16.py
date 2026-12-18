"""NPC pass 35 round 16: People.build guards accent and hair colour checks inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('local okAccentCheck = pcall(function() if not validColour(accent) then accent = nil end end)', flat, path)
                self.assertIn('if not okAccentCheck then accent = nil end', flat, path)
                self.assertIn('local okLockCheck = pcall(function() if not validColour(hair) then hair = nil end end)', flat, path)
                self.assertIn('if not okLockCheck then hair = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
