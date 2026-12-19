"""NPC pass 52 round 04: TownFolk: a late People sibling stops boot quietly instead of a red require (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round04(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/TownFolk.luau"), (H.MAP, "Server/TownFolk.luau")):
            s = H.text(base / rel)
            self.assertIn('local PeopleModule = script.Parent:WaitForChild("People", 5)', s)
            self.assertIn('local People = if PeopleModule then require(PeopleModule) else nil', s)
            start = H.section(s, "function TownFolk.start()", "-- Pass 11 round 6:")
            self.assertIn("if not People then", start)
            self.assertIn("return nil", start)
            self.assertNotIn('require(script.Parent:WaitForChild("People", 5))', s)
        self.assertEqual(H.text(H.BETA / "server/TownFolk.luau"), H.text(H.MAP / "Server/TownFolk.luau"))


if __name__ == "__main__":
    unittest.main()
