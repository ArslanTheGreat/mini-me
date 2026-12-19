"""NPC pass 40 round 15: TownFolk.nearestDoorway guards the doorway delta and distance math inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function nearestDoorway'):code.index('local function clearOfDoors')]
                flat = " ".join(block.split())
                self.assertIn('local okDelta, dx, dz, dist = pcall(function() local dx, dz = here.X - px, here.Z - pz local dist = math.sqrt(dx * dx + dz * dz) return dx, dz, dist end) if not okDelta then dx, dz, dist = 0, 0, 1e9 end', flat, path)
                self.assertIn('local dx, dz = here.X - px, here.Z - pz', block, path)
                self.assertIn('local dist = math.sqrt(dx * dx + dz * dz)', block, path)
                self.assertIn('if not okDelta then', block, path)


if __name__ == "__main__":
    unittest.main()
