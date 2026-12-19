"""NPC pass 24 round 11: People.walkLoop guards the humanoid WalkSpeed write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateIdle')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() humanoid.WalkSpeed = walkSpeed end)', flat, path)
                self.assertIn('humanoid.WalkSpeed = walkSpeed', block, path)


if __name__ == "__main__":
    unittest.main()
