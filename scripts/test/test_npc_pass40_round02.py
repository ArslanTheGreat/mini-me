"""NPC pass 40 round 02: TalkBox.short guards the text collapse inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass40Round02(unittest.TestCase):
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
                self.assertIn('local okOne, one = pcall(function() local one = string.gsub(tostring(text or ""), "%s+", " ") return one end)', flat, path)
                self.assertIn('if not okOne or type(one) ~= "string" then one = "" end', flat, path)
                self.assertIn('local one = string.gsub(tostring(text or ""), "%s+", " ")', block, path)


if __name__ == "__main__":
    unittest.main()
