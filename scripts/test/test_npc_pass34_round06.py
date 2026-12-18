"""NPC pass 34 round 06: TownFolk.cacheDoors guards log prints inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function cacheDoors'):code.index('local function nearestDoorway')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[Folk] %d doorways on record", #doors)) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
