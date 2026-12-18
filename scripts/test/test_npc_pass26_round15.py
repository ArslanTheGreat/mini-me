"""NPC pass 26 round 15: TownFolk.start guards the nearestDoorway call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('local okDoor, doorName, doorDist = pcall(function() local doorName, doorDist = nearestDoorway(spot) return doorName, doorDist end)', flat, path)
                self.assertIn('if not okDoor then doorName, doorDist = "none", 1e9 end', flat, path)
                self.assertIn('local doorName, doorDist = nearestDoorway(spot)', block, path)
                self.assertIn('local clear = clearAt(x, floorY, z)', block, path)


if __name__ == "__main__":
    unittest.main()
