"""NPC pass 40 round 08: NpcTalk.customLinesFor guards the seen line mark inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round08(unittest.TestCase):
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
                self.assertIn('pcall(function() seenLine[line] = true end)', flat, path)
                self.assertIn('if line ~= "" and not seenLine[line] then', flat, path)
                self.assertIn('seenLine[line] = true', block, path)
                self.assertIn('table.insert(out, line)', block, path)


if __name__ == "__main__":
    unittest.main()
