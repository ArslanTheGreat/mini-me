"""NPC pass 44 round 09: People.animateIdle guards the attentive idle sway zero inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass44Round09(unittest.TestCase):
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
                self.assertIn('pcall(function() sway = 0 end)', flat, path)
                self.assertIn('sway = 0', block, path)
                self.assertIn('if attentive then', block, path)


if __name__ == "__main__":
    unittest.main()
