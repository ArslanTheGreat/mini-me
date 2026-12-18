"""NPC pass 35 round 20: People.walkLoop guards speed tonumber conversion inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateIdle')]
                flat = " ".join(block.split())
                self.assertIn('local okSpeedNum, speedNum = pcall(tonumber, speed)', flat, path)
                self.assertIn('if not okSpeedNum then speedNum = nil end', flat, path)
                self.assertIn('local walkSpeed = safeWalkSpeed(speedNum)', flat, path)

if __name__ == "__main__":
    unittest.main()
