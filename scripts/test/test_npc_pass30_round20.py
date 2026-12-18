"""NPC pass 30 round 20: TownFolk start guards CFrame.lookAt call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local spot = Vector3.new'):code.index('if cfg.role == "sit" then')]
                flat = " ".join(block.split())
                self.assertIn('local okLook, look = pcall(function() local look = CFrame.lookAt(spot, Vector3.new(lookX, floorY + 3.0, lookZ)) return look end)', flat, path)
                self.assertIn('if not okLook or not look then look = CFrame.new(spot) end', flat, path)

if __name__ == "__main__":
    unittest.main()
