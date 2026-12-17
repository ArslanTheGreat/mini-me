"""NPC pass 2 round 19: People.walkLoop trusts non-Vector3, NaN and duplicated waypoints."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round19(unittest.TestCase):
    def test_walk_loop_rejects_bad_and_zero_direction_waypoints(self) -> None:
        spec = r"""
local m = People.build({
  id = "walker", name = "Walker", role = "walk",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Walking." },
})
m.Parent = { _children = {} }
local ok1, r1 = pcall(function() return People.walkLoop(m, { Vector3.new(0, 3, 0), "not a point" }, 4.5) end)
want(ok1, "non-Vector3 waypoint must not error")
want(r1 == nil, "non-Vector3 waypoint must be rejected")
local ok2, r2 = pcall(function() return People.walkLoop(m, { Vector3.new(0, 3, 0), Vector3.new(0 / 0, 3, 0) }, 4.5) end)
want(ok2, "NaN waypoint must not error")
want(r2 == nil, "NaN waypoint must be rejected")
local ok3, r3 = pcall(function() return People.walkLoop(m, { Vector3.new(5, 3, 5), Vector3.new(5, 3, 5) }, 4.5) end)
want(ok3, "duplicate waypoints must not error")
want(r3 == nil, "identical first two waypoints have zero look direction and must be rejected")
local r4 = People.walkLoop(m, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(r4 ~= nil, "valid waypoints still start a walker")
print("PASS NPC P2 R19")
"""
        h.run_people(spec, "PASS NPC P2 R19")


if __name__ == "__main__":
    unittest.main()
