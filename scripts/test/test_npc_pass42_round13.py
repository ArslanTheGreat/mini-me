"""NPC pass 40 round 13: TownFolk.cacheDoors guards the doorway cache reset inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function cacheDoors'):code.index('local function nearestDoorway')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() doors = {} end)', flat, path)
                self.assertIn('doors = {}', block, path)
                self.assertIn('local function cacheDoors()', block, path)


if __name__ == "__main__":
    unittest.main()
