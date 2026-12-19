"""NPC pass 38 round 06: NpcTalk.customLinesFor guards the custom line insert inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function customLinesFor'):code.index('function NpcTalk.linesFor')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.insert(out, line) end)', flat, path)
                self.assertIn('if line ~= "" and not seenLine[line] then', flat, path)
                self.assertIn('table.insert(out, line)', block, path)
                self.assertIn('seenLine[line] = true', block, path)


if __name__ == "__main__":
    unittest.main()
