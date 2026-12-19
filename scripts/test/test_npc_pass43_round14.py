"""NPC pass 40 round 14: TownFolk.clearAt guards the overlap fallback clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clearAt'):code.index('local function cacheDoors')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() parts = nil end)', flat, path)
                self.assertIn('parts = nil', block, path)
                self.assertIn('if not okBox then', block, path)


if __name__ == "__main__":
    unittest.main()
