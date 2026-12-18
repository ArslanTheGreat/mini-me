"""NPC pass 29 round 04: TalkBox say guards short line call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function TalkBox.say'):code.index('build()\nplace()')]
                flat = " ".join(block.split())
                self.assertIn('local okLine, line = pcall(function() return short(lines[index]) end)', flat, path)
                self.assertIn('if not okLine or type(line) ~= "string" then line = "" end', flat, path)

if __name__ == "__main__":
    unittest.main()
