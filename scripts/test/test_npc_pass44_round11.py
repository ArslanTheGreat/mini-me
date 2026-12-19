"""NPC pass 44 round 11: People.animateWalk guards the idle walk phase step inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function animateWalk'):code.index('local function turnBody')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() entry.walkPhase = (entry.walkPhase or 0) + dt * 0.7 end)', flat, path)
                self.assertIn('entry.walkPhase = (entry.walkPhase or 0) + dt * 0.7', block, path)
                self.assertIn('local stride = if moving then 1 else 0', block, path)


if __name__ == "__main__":
    unittest.main()
