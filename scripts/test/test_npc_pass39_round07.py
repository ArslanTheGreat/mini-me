"""NPC pass 38 round 07: NpcTalk.linesFor guards the default line insert inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.linesFor'):code.index('local function inTownFolk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(out, line) end)', flat, path)
                self.assertIn('if okLine and line ~= "" then', flat, path)
                self.assertIn('table.insert(out, line)', block, path)
                self.assertIn('local okLine, line = pcall(clipLine, chosen[index])', block, path)


if __name__ == "__main__":
    unittest.main()
