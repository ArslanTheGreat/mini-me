"""NPC pass 40 round 10: People.animateIdle guards the head yaw blend inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function animateIdle'):code.index('local function animateWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() entry.headYaw = (entry.headYaw or 0) + (wantedYaw - (entry.headYaw or 0)) * blend end)', flat, path)
                self.assertIn('entry.headYaw = (entry.headYaw or 0) + (wantedYaw - (entry.headYaw or 0)) * blend', block, path)
                self.assertIn('local blend = math.clamp(dt * 5, 0, 1)', block, path)


if __name__ == "__main__":
    unittest.main()
