"""NPC pass 2 round 18: People.walkLoop accepts NaN, infinite, negative and zero speed."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round18(unittest.TestCase):
    def test_walk_loop_replaces_bad_speed_with_default(self) -> None:
        spec = r"""
local m = People.build({
  id = "walker", name = "Walker", role = "walk",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Walking." },
})
m.Parent = { _children = {} }
local h = m:FindFirstChildOfClass("Humanoid")
local points = { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }
for _, bad in ipairs({ 0 / 0, math.huge, -math.huge, -4, 0 }) do
  local ok, e = pcall(function() return People.walkLoop(m, points, bad) end)
  want(ok, "walkLoop must not error on speed " .. tostring(bad) .. ": " .. tostring(e))
  want(e ~= nil, "walker still starts on speed " .. tostring(bad))
  want(h.WalkSpeed == 5, "bad speed " .. tostring(bad) .. " must fall back to 5, got " .. tostring(h.WalkSpeed))
end
People.walkLoop(m, points, 4.5)
want(h.WalkSpeed == 4.5, "a valid speed is kept")
print("PASS NPC P2 R18")
"""
        h.run_people(spec, "PASS NPC P2 R18")


if __name__ == "__main__":
    unittest.main()
