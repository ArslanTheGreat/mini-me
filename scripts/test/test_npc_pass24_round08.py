"""NPC pass 24 round 08: NpcTalk.customLinesFor guards the PersonLine attribute read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function customLinesFor'):code.index('function NpcTalk.linesFor')]
                flat = " ".join(block.split())
                self.assertIn('local okLine, raw = pcall(function() local raw = model:GetAttribute("PersonLine") return raw end)', flat, path)
                self.assertIn('if not okLine then raw = nil end', flat, path)
                self.assertIn('local raw = model:GetAttribute("PersonLine")', block, path)
                self.assertIn('if type(raw) ~= "string" then', block, path)


if __name__ == "__main__":
    unittest.main()
