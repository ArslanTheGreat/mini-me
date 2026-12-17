"""NPC pass 2 round 4: People.build accepts a non-Model rig or a rig with no Humanoid."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round04(unittest.TestCase):
    def test_build_rejects_non_model_or_humanoidless_rigs(self) -> None:
        spec = r"""
Players.CreateHumanoidModelFromDescription = function()
  return Instance.new("Part")
end
local bad = People.build({
  id = "part_rig", name = "Part Rig", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Not a model." },
})
want(bad == nil, "a non-Model rig result must be rejected")
Players.CreateHumanoidModelFromDescription = function()
  local m = Instance.new("Model")
  local p = Instance.new("Part")
  p.Name = "Torso"
  p.Parent = m
  return m
end
local headless = People.build({
  id = "no_humanoid", name = "No Humanoid", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "No humanoid." },
})
want(headless == nil, "a Model with no Humanoid must be rejected")
print("PASS NPC P2 R04")
"""
        h.run_people(spec, "PASS NPC P2 R04")


if __name__ == "__main__":
    unittest.main()
