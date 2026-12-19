"""NPC pass 40 round 11: People.animateWalk guards the walk speed clamp inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass42Round11(unittest.TestCase):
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
                self.assertIn('pcall(function() speed = math.min(velocity.Magnitude, 12) end)', flat, path)
                self.assertIn('speed = math.min(velocity.Magnitude, 12)', block, path)
                self.assertIn('if velocity and finite(velocity.Magnitude) then', block, path)


if __name__ == "__main__":
    unittest.main()
