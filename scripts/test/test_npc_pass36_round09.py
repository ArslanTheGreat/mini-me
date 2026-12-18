"""NPC pass 36 round 09: People.faceOn guards each eye frame and corner creation and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function faceOn'):code.index('function People.build')]
                flat = " ".join(block.split())
                self.assertIn('local okEye = pcall(function() local e = Instance.new("Frame") e.Name = if x < 0.5 then "EyeLeft" else "EyeRight" e.BackgroundColor3 = Color3.fromRGB(48, 36, 34) e.BorderSizePixel = 0 e.Position = UDim2.fromScale(x, eyeY) e.Size = UDim2.fromScale(eyeWidth, eyeHeight) e.Parent = gui local c = Instance.new("UICorner") c.CornerRadius = UDim.new(1, 0) c.Parent = e end)', flat, path)
                self.assertIn('e.Parent = gui', block, path)
                self.assertIn('c.Parent = e', block, path)


if __name__ == "__main__":
    unittest.main()
