"""NPC pass 40 round 15: TownFolk.nearestDoorway guards the door position copy inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round15(unittest.TestCase):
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
                self.assertIn('pcall(function() px, pz = x, z end)', flat, path)
                self.assertIn('px, pz = x, z', block, path)
                self.assertIn('if ok then', block, path)


if __name__ == "__main__":
    unittest.main()
