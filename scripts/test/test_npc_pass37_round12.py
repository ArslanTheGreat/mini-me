"""NPC pass 37 round 12: People.build guards the humanoid health, display, walk and state writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() humanoid.MaxHealth = 1e6 humanoid.Health = 1e6 humanoid.BreakJointsOnDeath = false', flat, path)
                self.assertIn('humanoid:SetStateEnabled(Enum.HumanoidStateType.Swimming, false) end)', flat, path)
                self.assertIn('humanoid.MaxHealth = 1e6', block, path)
                self.assertIn('humanoid.WalkSpeed = 5', block, path)


if __name__ == "__main__":
    unittest.main()
