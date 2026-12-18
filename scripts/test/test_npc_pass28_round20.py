"""NPC pass 28 round 20: TalkBox.build guards the More button creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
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
                self.assertIn('local okMore = pcall(function() more = Instance.new("TextButton") more.Name = "More"', flat, path)
                self.assertIn('more.Parent = box end)', flat, path)
                self.assertIn('if not okMore then more = nil end', flat, path)
                self.assertIn('more.Activated:Connect(TalkBox.hide)', block, path)

if __name__ == "__main__":
    unittest.main()
