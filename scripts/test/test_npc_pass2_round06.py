"""NPC pass 2 round 6: People.place accepts an infinite or NaN floor CFrame."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round06(unittest.TestCase):
    def test_place_rejects_non_finite_floor_cframe(self) -> None:
        spec = r"""
local m = People.build({
  id = "spot", name = "Spot", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "A spot." },
})
m.Parent = { _children = {} }
local root = m:FindFirstChild("HumanoidRootPart")
local before = root.CFrame
local ok = pcall(function() People.place(m, CFrame.new(math.huge, 3, 0)) end)
want(ok, "place must not crash on an infinite floor CFrame")
want(root.CFrame == before, "an infinite floor CFrame must not move the rig")
local ok2 = pcall(function() People.place(m, CFrame.new(0 / 0, 3, 0)) end)
want(ok2, "place must not crash on a NaN floor CFrame")
want(root.CFrame == before, "a NaN floor CFrame must not move the rig")
print("PASS NPC P2 R06")
"""
        h.run_people(spec, "PASS NPC P2 R06")


if __name__ == "__main__":
    unittest.main()
