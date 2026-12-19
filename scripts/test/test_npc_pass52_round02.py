"""NPC pass 52 round 02: People: join hooks are guarded and a leaving player drops its character connection (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round02(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/People.luau"), (H.MAP, "Server/People.luau")):
            s = H.text(base / rel)
            top = s[:s.index("local WAYPOINT_RADIUS")]
            self.assertIn("local characterHooks = {}", top)
            self.assertIn("characterHooks[plr] = hook", top)
            self.assertIn("characterHooks[plr] = nil", top)
            self.assertIn("Players.PlayerRemoving:Connect(function(plr)", top)
            self.assertIn("local okHook, hook = pcall(function()", top)
        self.assertEqual(H.text(H.BETA / "server/People.luau"), H.text(H.MAP / "Server/People.luau"))


if __name__ == "__main__":
    unittest.main()
