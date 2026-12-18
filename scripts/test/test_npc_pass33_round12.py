"""NPC pass 33 round 12: TownFolk.cacheDoors guards door name lower call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function cacheDoors'):code.index('local function nearestDoorway')]
                flat = " ".join(block.split())
                self.assertIn('local okLower, label = pcall(function() local label = string.lower(rawName) return label end)', flat, path)
                self.assertIn('if okLower and type(label) == "string" and string.find(label, "door", 1, true) then', flat, path)

if __name__ == "__main__":
    unittest.main()
