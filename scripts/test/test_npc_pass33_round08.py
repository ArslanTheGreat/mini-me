"""NPC pass 33 round 08: DeepWell spawnGirls guards buildGirl call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function spawnGirls'):code.index('function DeepWell.pulse')]
                flat = " ".join(block.split())
                self.assertIn('local okBuild, model = pcall(buildGirl, girl)', flat, path)
                self.assertIn('if not okBuild or not model then continue end', flat, path)

if __name__ == "__main__":
    unittest.main()
