"""NPC pass 32 round 15: TownFolk.pathClear guards clearAt call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function pathClear'):code.index('local started = false')]
                flat = " ".join(block.split())
                self.assertIn('local okPathClear, pathClearOk = pcall(clearAt, sx, fy, sz)', flat, path)
                self.assertIn('if not fy or not okPathClear or not pathClearOk or', flat, path)

if __name__ == "__main__":
    unittest.main()
