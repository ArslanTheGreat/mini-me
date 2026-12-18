"""NPC pass 25 round 01: TalkBox.build guards the catcher, close and more Activated connections inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() catcher.Activated:Connect(TalkBox.hide) end)', flat, path)
                self.assertIn('pcall(function() close.Activated:Connect(TalkBox.hide) end)', flat, path)
                self.assertIn('pcall(function() more.Activated:Connect(TalkBox.hide) end)', flat, path)
                self.assertIn('catcher.Activated:Connect(TalkBox.hide)', block, path)
                self.assertIn('close.Activated:Connect(TalkBox.hide)', block, path)
                self.assertIn('more.Activated:Connect(TalkBox.hide)', block, path)


if __name__ == "__main__":
    unittest.main()
