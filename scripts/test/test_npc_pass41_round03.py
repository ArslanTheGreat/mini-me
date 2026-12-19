"""NPC pass 40 round 03: TalkBox.short guards the cut punctuation cleanup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function short('):code.index('local function shortName')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() cut = string.gsub(cut, "[,;:]+$", "") end)', flat, path)
                self.assertIn('cut = string.gsub(cut, "[,;:]+$", "")', block, path)
                self.assertIn('if tooLong(one, MAX_LINE) then', block, path)


if __name__ == "__main__":
    unittest.main()
