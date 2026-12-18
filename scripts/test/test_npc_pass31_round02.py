"""NPC pass 31 round 02: TalkBox.build guards the speaker rule creation, sizing and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round02(unittest.TestCase):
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
                self.assertIn('local okRule = pcall(function() local rule = Instance.new("Frame") rule.Name = "WhoRule" rule.BackgroundColor3 = Color3.fromRGB(186, 146, 84) rule.BackgroundTransparency = 0.35 rule.BorderSizePixel = 0 rule.Position = UDim2.new(0, 12, 0, 31) rule.Size = UDim2.new(1, -24, 0, 1) rule.ZIndex = 3 rule.Parent = box end)', flat, path)
                self.assertIn('rule.Name = "WhoRule"', block, path)
                self.assertIn('rule.Parent = box', block, path)


if __name__ == "__main__":
    unittest.main()
