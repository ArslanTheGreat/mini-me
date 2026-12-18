"""NPC pass 29 round 03: TalkBox build guards CloseButton.make inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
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
                self.assertIn('local close = nil local okClose = pcall(function() close = CloseButton.make(box) close.ZIndex = 4 end)', flat, path)
                self.assertIn('if not okClose then close = nil end', flat, path)
                self.assertIn('pcall(function() close.Activated:Connect(TalkBox.hide) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
