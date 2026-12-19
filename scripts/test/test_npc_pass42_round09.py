"""NPC pass 40 round 09: People.animateIdle guards the idle scan yaw calculation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function animateIdle'):code.index('local function animateWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() wantedYaw = math.sin((entry.clock or 0) * 0.35 + (entry.phase or 0)) * 0.28 * scanScale end)', flat, path)
                self.assertIn('wantedYaw = math.sin((entry.clock or 0) * 0.35 + (entry.phase or 0)) * 0.28 * scanScale', block, path)
                self.assertIn('local wantedYaw = 0', block, path)


if __name__ == "__main__":
    unittest.main()
