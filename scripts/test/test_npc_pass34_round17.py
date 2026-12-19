"""NPC pass 34 round 17: People.build guards part lookups inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function place')]
                flat = " ".join(block.split())
                self.assertIn('local okFindPart, p = pcall(function() local p = model:FindFirstChild(name) return p end)', flat, path)
                self.assertIn('if not okFindPart then p = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
