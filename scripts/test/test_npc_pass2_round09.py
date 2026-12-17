"""NPC pass 2 round 9: TownFolk walker waypoints with no floor float at y=3."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round09(unittest.TestCase):
    def test_walker_loop_skips_missing_floor_instead_of_or_zero(self) -> None:
        town = h.town_source()
        start = town[town.index("function TownFolk.start()"):town.index("TownFolk.FOLK = FOLK")]
        loop_log = start[start.index("if cfg.loop then"):start.index("else\n\t\t\tx, z = findSpot")]
        self.assertIn("local y = floorAt(wp.X, wp.Z, 20)", loop_log)
        self.assertNotIn("floorAt(wp.X, wp.Z, 20) or 0", loop_log)
        self.assertIn("if missing or #path < 2 then", loop_log)
        self.assertIn("continue", loop_log)
        self.assertIn("People.walkLoop(model, path, 4.5)", start)
        self.assertEqual(h.text(h.MAP / "Server" / "TownFolk.luau"), town)


if __name__ == "__main__":
    unittest.main()
