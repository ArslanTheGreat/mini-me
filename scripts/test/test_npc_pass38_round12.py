"""NPC pass 38 round 12: People.walkLoop guards zero-length segment warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() warn("[People] walkLoop refused a zero-length waypoint segment") end)', flat, path)


if __name__ == "__main__":
    unittest.main()
