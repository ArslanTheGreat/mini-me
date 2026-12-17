"""NPC pass 2 round 5: People.place assumes root and foot are BaseParts."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round05(unittest.TestCase):
    def test_place_does_not_crash_on_non_part_root_or_leg(self) -> None:
        spec = r"""
local m = Instance.new("Model")
local root = Instance.new("Folder")
root.Name = "HumanoidRootPart"
root.Parent = m
local leg = Instance.new("Folder")
leg.Name = "Left Leg"
leg.Parent = m
local ok, err = pcall(function()
  People.place(m, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
end)
want(ok, "place must not crash on non-part root or leg: " .. tostring(err))
want(m:GetPivot() ~= nil, "a malformed rig still pivots to the floor")
print("PASS NPC P2 R05")
"""
        h.run_people(spec, "PASS NPC P2 R05")


if __name__ == "__main__":
    unittest.main()
