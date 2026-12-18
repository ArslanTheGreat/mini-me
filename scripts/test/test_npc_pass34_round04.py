"""NPC pass 34 round 04: TalkBox.build guards the more button creation, config and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round04(unittest.TestCase):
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
                self.assertIn('local okMore = pcall(function() more = Instance.new("TextButton") more.Name = "More" more.BackgroundTransparency = 1 more.Font = FONT more.TextSize = TEXT more.TextColor3 = Color3.fromRGB(245, 241, 230) more.Text = "…" more.AnchorPoint = Vector2.new(1, 1) more.Position = UDim2.new(1, -6, 1, -6) more.Size = UDim2.fromOffset(44, 26) more.ZIndex = 4 more.Parent = box end)', flat, path)
                self.assertIn('if not okMore then more = nil end', flat, path)
                self.assertIn('more.Name = "More"', block, path)
                self.assertIn('more.Parent = box', block, path)


if __name__ == "__main__":
    unittest.main()
