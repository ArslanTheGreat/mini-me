"""NPC pass 52 round 03: People: place raycast params are guarded at boot (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round03(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/People.luau"), (H.MAP, "Server/People.luau")):
            s = H.text(base / rel)
            self.assertIn("-- Pass 52 round 03: guard the place raycast params at boot.", s)
            self.assertIn("local okParams, params = pcall(function()", s)
            self.assertIn("if not okParams or not params then", s)
            self.assertNotIn("\tlocal params = RaycastParams.new()\n\tparams.FilterType = Enum.RaycastFilterType.Exclude", s)
        self.assertEqual(H.text(H.BETA / "server/People.luau"), H.text(H.MAP / "Server/People.luau"))


if __name__ == "__main__":
    unittest.main()
