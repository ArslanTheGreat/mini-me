"""NPC pass 40 round 14: TownFolk.clearOfDoors guards the span max inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clearOfDoors'):code.index('local function farFromOccupied')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() span = math.max(sx, sz) end)', flat, path)
                self.assertIn('span = math.max(sx, sz)', block, path)
                self.assertIn('if type(sx) == "number" and type(sz) == "number" then', block, path)


if __name__ == "__main__":
    unittest.main()
