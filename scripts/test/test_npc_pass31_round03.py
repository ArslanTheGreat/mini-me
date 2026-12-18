"""NPC pass 31 round 03: TalkBox.build guards the shared close button build and z-order write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('local okCloseMake, close = pcall(function() local close = CloseButton.make(box) close.ZIndex = 4 return close end)', flat, path)
                self.assertIn('if not okCloseMake then close = nil end', flat, path)
                self.assertIn('CloseButton.make(box)', block, path)
                self.assertIn('close.ZIndex = 4', block, path)


if __name__ == "__main__":
    unittest.main()
