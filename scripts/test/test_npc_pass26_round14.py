"""NPC pass 26 round 14: TownFolk.start guards the clearAt clearance report call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start()'):code.index('TownFolk.FOLK = FOLK')]
                flat = " ".join(block.split())
                self.assertIn('local okClear, clear = pcall(function() local clear = clearAt(x, floorY, z) return clear end)', flat, path)
                self.assertIn('if not okClear then clear = nil end', flat, path)
                self.assertIn('local clear = clearAt(x, floorY, z)', block, path)
                self.assertIn('nearestDoorway(spot)', block, path)


if __name__ == "__main__":
    unittest.main()
