"""NPC pass 40 round 03: TalkBox.short guards the punctuation cleanup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round03(unittest.TestCase):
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
                self.assertIn('local okClean, clean = pcall(function() local clean = string.gsub(one, "[,;:]+$", "") return clean end)', flat, path)
                self.assertIn('if not okClean or type(clean) ~= "string" then clean = one end', flat, path)
                self.assertIn('local clean = string.gsub(one, "[,;:]+$", "")', block, path)
                self.assertIn('if clean ~= one then', block, path)


if __name__ == "__main__":
    unittest.main()
