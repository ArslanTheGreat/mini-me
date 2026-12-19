"""NPC pass 40 round 19: DeepWell.buildPortal guards the rune part call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() part(model, "Rune", Vector3.new(1.2, 1.2, 1.2), CFrame.new(centre + Vector3.new(math.cos(a) * 8.6, 0.9, math.sin(a) * 4.2)), Color3.fromRGB(130, 220, 255), Enum.Material.Neon) end)', flat, path)
                self.assertIn('part(model, "Rune", Vector3.new(1.2, 1.2, 1.2), CFrame.new(centre + Vector3.new(math.cos(a) * 8.6, 0.9, math.sin(a) * 4.2)), Color3.fromRGB(130, 220, 255), Enum.Material.Neon)', block, path)
                self.assertIn('for i = 1, 4 do', block, path)


if __name__ == "__main__":
    unittest.main()
