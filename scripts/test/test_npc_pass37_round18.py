"""NPC pass 37 round 18: DeepWell.buildPortal guards the rim Highlight creation, config and attachment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal(): Model'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('local okRim = pcall(function() local rim = Instance.new("Highlight") rim.Name = "Rim" rim.FillTransparency = 1 rim.OutlineColor = Color3.fromRGB(180, 150, 255) rim.OutlineTransparency = 0.05 rim.DepthMode = Enum.HighlightDepthMode.Occluded rim.Parent = model end)', flat, path)
                self.assertIn('rim.Name = "Rim"', block, path)
                self.assertIn('rim.Parent = model', block, path)


if __name__ == "__main__":
    unittest.main()
