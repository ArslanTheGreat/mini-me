"""NPC pass 28 round 19: TalkBox.build guards the divider rule creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('local okRule = pcall(function() local rule = Instance.new("Frame") rule.Name = "WhoRule"', flat, path)
                self.assertIn('rule.Parent = box end)', flat, path)
                self.assertIn('if not okRule then', flat, path)

if __name__ == "__main__":
    unittest.main()
