"""NPC pass 40 round 18: DeepWell.buildPortal guards the portal step part call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() part(model, "Portal step", Vector3.new(18, 0.5, 9), CFrame.new(centre + Vector3.new(0, 0.05, 0)), Color3.fromRGB(180, 174, 164), Enum.Material.Cobblestone) end)', flat, path)
                self.assertIn('part(model, "Portal step", Vector3.new(18, 0.5, 9), CFrame.new(centre + Vector3.new(0, 0.05, 0)), Color3.fromRGB(180, 174, 164), Enum.Material.Cobblestone)', block, path)
                self.assertIn('local face = part(model, "Portal face"', block, path)


if __name__ == "__main__":
    unittest.main()
