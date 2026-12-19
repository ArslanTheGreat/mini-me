"""NPC pass 27 round 04: TalkBox.build guards the speaker label creation, name and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function build()'):code.index('local function place()')]
                flat = " ".join(block.split())
                self.assertIn('local okWhoMake = pcall(function() who = Instance.new("TextLabel") who.Name = "Who"', flat, path)
                self.assertIn('if not okWhoMake then who = nil end', flat, path)
                self.assertIn('who = Instance.new("TextLabel")', block, path)
                self.assertIn('who.Name = "Who"', block, path)
                self.assertIn('who.Parent = box', block, path)


if __name__ == "__main__":
    unittest.main()
