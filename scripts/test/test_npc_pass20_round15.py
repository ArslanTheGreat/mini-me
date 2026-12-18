"""NPC pass 20 round 15: People turns health display off as well as name display"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round15(unittest.TestCase):
    def test_health_display_is_off(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff", code, path)
            self.assertIn("humanoid.NameDisplayDistance = 0", code, path)
            self.assertIn("humanoid.HealthDisplayDistance = 0", code, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))


if __name__ == "__main__":
    unittest.main()
