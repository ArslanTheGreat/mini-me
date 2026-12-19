"""NPC pass 38 round 14: People.untrack guards the tracked walker removal inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function untrack'):code.index('People.place = place')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() table.remove(tracked, i) end)', flat, path)
                self.assertIn('if tracked[i].model == model then', flat, path)
                self.assertIn('table.remove(tracked, i)', block, path)
                self.assertIn('for i = #tracked, 1, -1 do', block, path)


if __name__ == "__main__":
    unittest.main()
