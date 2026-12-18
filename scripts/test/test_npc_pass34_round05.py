"""NPC pass 34 round 05: TownFolk.clearOfDoors guards delta subtraction inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round05(unittest.TestCase):
    def test_round05_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clearOfDoors'):code.index('local MIN_SPOT = 10')]
                flat = " ".join(block.split())
                self.assertIn('local okDelta, dx, dz = pcall(function() local dx, dz = px - x, pz - z return dx, dz end)', flat, path)
                self.assertIn('if not okDelta then dx, dz = nil, nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
