"""NPC pass 40 round 13: TownFolk.nearestDoorway guards the door distance store inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function nearestDoorway'):code.index('local function clearOfDoors')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() bestDist = dist end)', flat, path)
                self.assertIn('bestDist = dist', block, path)
                self.assertIn('if dist < bestDist then', block, path)


if __name__ == "__main__":
    unittest.main()
