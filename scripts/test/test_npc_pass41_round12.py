"""NPC pass 40 round 12: People.animateIdle guards the idle clock step inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass41Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function animateIdle'):code.index('local function animateWalk')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() entry.clock = entry.clock + dt end)', flat, path)
                self.assertIn('entry.clock = entry.clock + dt', block, path)
                self.assertIn('if not finite(entry.clock) then entry.clock = 0 end', block, path)


if __name__ == "__main__":
    unittest.main()
