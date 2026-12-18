"""NPC pass 33 round 09: DeepWell spawnGirls guards People.stand call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function spawnGirls'):code.index('function DeepWell.pulse')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() People.stand(model, CFrame.lookAt(spot, spot + Vector3.new(0, 0, 10))) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
