"""NPC pass 37 round 11: NpcTalk nameFor guards final label trim call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function nameFor'):code.index('local function lastLineFor')]
                flat = " ".join(block.split())
                self.assertIn('local okLabel, trimmedLabel = pcall(function() local trimmedLabel = trim(label) return trimmedLabel end)', flat, path)
                self.assertIn('if okLabel and type(trimmedLabel) == "string" then label = trimmedLabel end', flat, path)


if __name__ == "__main__":
    unittest.main()
