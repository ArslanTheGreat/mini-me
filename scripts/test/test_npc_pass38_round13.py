"""NPC pass 38 round 13: People.walkLoop guards the zero-length segment warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.walkLoop'):code.index('local function animateIdle')]
                flat = " ".join(block.split())
                self.assertIn('if not finite(span) or (b - a).Magnitude < MIN_SEGMENT then pcall(function() warn("[People] walkLoop refused a zero-length waypoint segment") end) return nil end', flat, path)
                self.assertIn('warn("[People] walkLoop refused a zero-length waypoint segment")', block, path)
                self.assertIn('local span = (b - a).Magnitude', block, path)


if __name__ == "__main__":
    unittest.main()
