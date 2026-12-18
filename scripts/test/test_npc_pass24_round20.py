"""NPC pass 24 round 20: DeepWell.spawnGirls guards attaching a built girl and setting Home inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function spawnGirls'):code.index('function DeepWell.pulse')]
                flat = " ".join(block.split())
                self.assertIn('local okAttach = pcall(function() model.Parent = folder model:SetAttribute("Home", spot) end)', flat, path)
                self.assertIn('if not okAttach then pcall(function() model:Destroy() end) continue end', flat, path)
                self.assertIn('model.Parent = folder', block, path)
                self.assertIn('model:SetAttribute("Home", spot)', block, path)


if __name__ == "__main__":
    unittest.main()
