"""NPC pass 36 round 16: People.walkLoop guards identical first-gap warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round16(unittest.TestCase):
    def test_round16_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() warn("[People] walkLoop refused identical first two waypoints") end)', flat, path)


if __name__ == "__main__":
    unittest.main()
