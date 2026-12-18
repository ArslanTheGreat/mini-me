"""NPC pass 35 round 17: TalkBox.say guards place call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.say(name, lines)'):code.index('build()\nplace()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() place() end)', flat, path)

if __name__ == "__main__":
    unittest.main()
