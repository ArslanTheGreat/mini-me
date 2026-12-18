"""NPC pass 32 round 07: DeepWell part helper guards Part creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function part('):code.index('local function buildPortal')]
                flat = " ".join(block.split())
                self.assertIn('local okPart, p = pcall(function() return Instance.new("Part") end)', flat, path)
                self.assertIn('if not okPart or not p then return nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
