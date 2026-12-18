"""NPC pass 29 round 05: TalkBox say guards shortName call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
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
                self.assertIn('local okShort, shorted = pcall(function() shownName = shortName(name) end)', flat, path)
                self.assertIn('if not okShort or type(shownName) ~= "string" then shownName = "" end', flat, path)

if __name__ == "__main__":
    unittest.main()
