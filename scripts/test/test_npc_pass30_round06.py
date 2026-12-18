"""NPC pass 30 round 06: People build guards humanoid residual state writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('humanoid.MaxHealth = 1e6'):code.index('local lines = {}')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff humanoid.WalkSpeed = 5 humanoid.AutoRotate = true end)', flat, path)

if __name__ == "__main__":
    unittest.main()
