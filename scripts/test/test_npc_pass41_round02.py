"""NPC pass 40 round 02: TalkBox.short guards the clean trim inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function short('):code.index('local function shortName')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() one = string.gsub(clean, "%s+$", "") end)', flat, path)
                self.assertIn('one = string.gsub(clean, "%s+$", "")', block, path)
                self.assertIn('if clean ~= one then', block, path)


if __name__ == "__main__":
    unittest.main()
