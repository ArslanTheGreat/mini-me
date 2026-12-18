"""NPC pass 26 round 03: TalkBox.build guards the screen and box Parent attachments inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round03(unittest.TestCase):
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
                self.assertIn('pcall(function() screen.Parent = playerGui end)', flat, path)
                self.assertIn('pcall(function() box.Parent = screen end)', flat, path)
                self.assertIn('screen.Parent = playerGui', block, path)
                self.assertIn('box.Parent = screen', block, path)


if __name__ == "__main__":
    unittest.main()
