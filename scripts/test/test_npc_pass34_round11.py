"""NPC pass 34 round 11: People.faceOn guards the mouth frame and corner creation and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function faceOn'):code.index('function People.build')]
                flat = " ".join(block.split())
                self.assertIn('local okMouth = pcall(function() local mouth = Instance.new("Frame") mouth.Name = "Mouth" mouth.BackgroundColor3 = accent mouth.BorderSizePixel = 0 mouth.Position = UDim2.fromScale(0.4, mouthY) mouth.Size = UDim2.fromScale(mouthWidth, 0.05) mouth.Parent = gui local c = Instance.new("UICorner") c.CornerRadius = UDim.new(1, 0) c.Parent = mouth end)', flat, path)
                self.assertIn('mouth.Name = "Mouth"', block, path)
                self.assertIn('mouth.Parent = gui', block, path)


if __name__ == "__main__":
    unittest.main()
