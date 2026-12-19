"""NPC pass 40 round 09: People.animateWalk guards the moving walk phase step inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function animateWalk'):code.index('local function turnBody')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() entry.walkPhase = (entry.walkPhase or 0) + dt * (5.2 + speed * 0.45) end)', flat, path)
                self.assertIn('entry.walkPhase = (entry.walkPhase or 0) + dt * (5.2 + speed * 0.45)', block, path)
                self.assertIn('if moving then', block, path)


if __name__ == "__main__":
    unittest.main()
