"""NPC pass 29 round 08: People build guards torso colour writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() torso.Color = shirt torso.Material = Enum.Material.SmoothPlastic end)', flat, path)

if __name__ == "__main__":
    unittest.main()
