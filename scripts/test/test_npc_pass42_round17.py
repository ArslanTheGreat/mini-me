"""NPC pass 40 round 17: DeepWell.buildPortal guards the ring foot part call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local function buildGirl')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() part(model, "Ring foot", Vector3.new(4.4, 2.4, 4.4), CFrame.new(centre + Vector3.new(side * 7.2, 1.2, 0)), stone, Enum.Material.Limestone) end)', flat, path)
                self.assertIn('part(model, "Ring foot", Vector3.new(4.4, 2.4, 4.4), CFrame.new(centre + Vector3.new(side * 7.2, 1.2, 0)), stone, Enum.Material.Limestone)', block, path)
                self.assertIn('for _, side in ipairs({ -1, 1 }) do', block, path)


if __name__ == "__main__":
    unittest.main()
