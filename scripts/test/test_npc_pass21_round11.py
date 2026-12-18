"""NPC pass 21 round 11: People.nearWalker reads the other walker Position inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round11(unittest.TestCase):
    def test_near_walker_position_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nearWalker"):code.index("RunService.Heartbeat:Connect")]
            self.assertIn("local okHere, here = pcall(function()", block, path)
            self.assertIn("local here = other.root.Position", block, path)
            self.assertIn("if not okHere then", block, path)
            self.assertIn("if here and finite(here.X) and finite(here.Y) and finite(here.Z) then", block, path)
            self.assertNotIn("local delta = other.root.Position - anchor", block, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))


if __name__ == "__main__":
    unittest.main()
