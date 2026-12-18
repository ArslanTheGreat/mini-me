"""NPC pass 25 round 09: People.build guards the descendant CanQuery and CanTouch writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('if okPart and isPart then pcall(function() d.CanQuery = false d.CanTouch = false end) end', flat, path)
                self.assertIn('d.CanQuery = false', block, path)
                self.assertIn('d.CanTouch = false', block, path)


if __name__ == "__main__":
    unittest.main()
