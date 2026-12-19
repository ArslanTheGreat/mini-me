"""NPC pass 33 round 11: TownFolk.pathClear guards farFromOccupied call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathClear'):code.index('local started = false')]
                flat = " ".join(block.split())
                self.assertIn('local okFar, farOk = pcall(function() local fn = farFromOccupied(sx, sz, occupied or {}) return fn end)', flat, path)
                self.assertIn('or not okFar or not farOk or not okPathDoor or not pathDoor then', flat, path)

if __name__ == "__main__":
    unittest.main()
