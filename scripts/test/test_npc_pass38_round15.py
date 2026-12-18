"""NPC pass 38 round 15: People.walkLoop guards waypoint reached print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[People] %s reached waypoint %d at %.0f,%.0f,%.0f", tostring(model:GetAttribute("PersonName")), entry.index, target.X, target.Y, target.Z)) end)', flat, path)


if __name__ == "__main__":
    unittest.main()
