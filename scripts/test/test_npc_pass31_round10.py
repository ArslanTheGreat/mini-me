"""NPC pass 31 round 10: People.faceOn guards each brow frame creation, config and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function faceOn'):code.index('function People.build')]
                flat = " ".join(block.split())
                self.assertIn('local okBrow = pcall(function() local brow = Instance.new("Frame") brow.Name = if x < 0.5 then "BrowLeft" else "BrowRight" brow.BackgroundColor3 = browColour brow.BorderSizePixel = 0 brow.Position = UDim2.fromScale(x - 0.02, eyeY - 0.09) brow.Size = UDim2.fromScale(0.14, 0.035) brow.Parent = gui end)', flat, path)
                self.assertIn('brow.BackgroundColor3 = browColour', block, path)
                self.assertIn('brow.Parent = gui', block, path)


if __name__ == "__main__":
    unittest.main()
