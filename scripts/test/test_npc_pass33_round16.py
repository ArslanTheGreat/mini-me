"""NPC pass 33 round 16: People.sit guards People.stand call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.sit'):code.index('local function waypointOk')]
                flat = " ".join(block.split())
                self.assertIn('local okStand, entry = pcall(People.stand, model, seat)', flat, path)
                self.assertIn('if not okStand then return nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
