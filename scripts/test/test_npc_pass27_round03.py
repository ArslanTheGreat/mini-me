"""NPC pass 27 round 03: TalkBox.build guards the corner and stroke decoration creation and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round03(unittest.TestCase):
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
                self.assertIn('local okDecor = pcall(function() local corner = Instance.new("UICorner") corner.CornerRadius = UDim.new(0, 10) corner.Parent = box local stroke = Instance.new("UIStroke") stroke.Color = Color3.fromRGB(186, 146, 84) stroke.Parent = box end)', flat, path)
                self.assertIn('local corner = Instance.new("UICorner")', block, path)
                self.assertIn('local stroke = Instance.new("UIStroke")', block, path)
                self.assertIn('stroke.Parent = box', block, path)


if __name__ == "__main__":
    unittest.main()
