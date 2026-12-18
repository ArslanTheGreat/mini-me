"""NPC pass 36 round 01: TalkBox.build guards screen creation, naming and config inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round01(unittest.TestCase):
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
                self.assertIn('local okScreen = pcall(function() screen = Instance.new("ScreenGui") screen.Name = "HG_TalkScreen" screen.ResetOnSpawn = false screen.IgnoreGuiInset = true screen.DisplayOrder = 41 end)', flat, path)
                self.assertIn('if not okScreen then screen = nil end', flat, path)
                self.assertIn('screen = Instance.new("ScreenGui")', block, path)
                self.assertIn('screen.DisplayOrder = 41', block, path)


if __name__ == "__main__":
    unittest.main()
