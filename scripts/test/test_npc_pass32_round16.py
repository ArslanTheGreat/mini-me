"""NPC pass 32 round 16: TownFolk.pathClear guards clearOfDoors call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathClear'):code.index('local started = false')]
                flat = " ".join(block.split())
                self.assertIn('local okPathDoor, pathDoor = pcall(function() local fn = clearOfDoors(sx, sz) return fn end)', flat, path)
                self.assertIn('or not okPathDoor or not pathDoor then', flat, path)

if __name__ == "__main__":
    unittest.main()
