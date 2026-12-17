"""NPC pass 2 round 8: TownFolk findSpot returns a blocked hole spot after the ring fails."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round08(unittest.TestCase):
    def test_find_spot_returns_nil_when_no_ring_spot_is_clear(self) -> None:
        town = h.town_source()
        find = town[town.index("local function findSpot"):town.index("local started = false")]
        start = town[town.index("function TownFolk.start()"):town.index("TownFolk.FOLK = FOLK")]
        self.assertIn("return nil, nil", find)
        self.assertNotIn("return x, z", find[find.index("for _, off in ipairs(ring)"):])
        self.assertIn("if not x or not z then", start)
        self.assertLess(start.index("x, z = findSpot(cfg.x, cfg.z)"), start.index("if not x or not z then"))
        self.assertIn("continue", start[start.index("if not x or not z then"):])
        prefix = "local function floorAt() return nil end\nlocal function clearAt() return false end\nlocal function want(ok, what) if not ok then error('BAD ' .. what) end end\n"
        spec = r"""
local x, z = findSpot(4200, 790)
want(x == nil and z == nil, "no clear floor spot must return nil, got " .. tostring(x) .. "," .. tostring(z))
floorAt = function() return 3 end
clearAt = function() return true end
local x2, z2 = findSpot(4200, 790)
want(x2 == 4200 and z2 == 790, "the home spot is kept when it is clear")
print("PASS NPC P2 R08")
"""
        h.run_text(prefix, find, spec, "PASS NPC P2 R08")
        self.assertEqual(h.text(h.MAP / "Server" / "TownFolk.luau"), town)


if __name__ == "__main__":
    unittest.main()
