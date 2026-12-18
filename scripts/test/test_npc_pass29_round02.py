"""NPC pass 29 round 02: TalkBox build guards talk box creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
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
                self.assertIn('local okBox = pcall(function() box = Instance.new("Frame") box.Name = "HG_TalkBox" box.Visible = false box.ZIndex = 2 box.BackgroundColor3 = Color3.fromRGB(18, 20, 26) box.BackgroundTransparency = 0.08 box.BorderSizePixel = 0 end)', flat, path)
                self.assertIn('if not okBox then box = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
