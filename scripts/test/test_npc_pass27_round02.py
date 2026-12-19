"""NPC pass 27 round 02: TalkBox.build guards the catcher button creation, name and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('local okCatcher = pcall(function() catcher = Instance.new("TextButton") catcher.Name = "HG_TalkCatcher"', flat, path)
                self.assertIn('if not okCatcher then catcher = nil end', flat, path)
                self.assertIn('catcher = Instance.new("TextButton")', block, path)
                self.assertIn('catcher.Parent = screen', block, path)


if __name__ == "__main__":
    unittest.main()
