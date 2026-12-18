"""NPC pass 31 round 17: DeepWell.buildPortal guards the sign posts, board, sign text and sign light build inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal(): Model'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('local okSign = pcall(function() for _, side in ipairs({ -1, 1 }) do part(model, "Sign post", Vector3.new(0.6, 10, 0.6), CFrame.new(centre + Vector3.new(side * 5, 5, -3.4)), Color3.fromRGB(90, 64, 44), Enum.Material.Wood) end local board = part(model, "Sign board", Vector3.new(11, 3.4, 0.5), CFrame.new(centre + Vector3.new(0, 15.4, -3.2)), Color3.fromRGB(38, 30, 48), Enum.Material.Wood) local gui = Instance.new("SurfaceGui") gui.Face = Enum.NormalId.Front gui.CanvasSize = Vector2.new(440, 140) gui.Parent = board local label = Instance.new("TextLabel") label.BackgroundTransparency = 1 label.Size = UDim2.fromScale(1, 1) label.Font = Enum.Font.GothamBlack label.TextScaled = true label.TextColor3 = Color3.fromRGB(255, 226, 160) label.Text = "DEEP WELL" label.Parent = gui local signLight = Instance.new("SurfaceLight") signLight.Face = Enum.NormalId.Front signLight.Range = 18 signLight.Brightness = 1.15 signLight.Color = Color3.fromRGB(255, 214, 150) signLight.Parent = board end)', flat, path)
                self.assertIn('label.Text = "DEEP WELL"', block, path)
                self.assertIn('signLight.Parent = board', block, path)


if __name__ == "__main__":
    unittest.main()
