"""NPC pass 1 round 2: no welded fake parts, no head boards, no name or health over head."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round02(unittest.TestCase):
    def test_people_has_no_welded_parts_or_head_labels(self) -> None:
        code = H.code_only(H.text(H.BETA / "server" / "People.luau"))
        for gone in ("Weld", "WeldConstraint", 'Instance.new("Part")', "NameBoard", "BubbleBoard",
                     "Hair", "Hat", "Apron", "Stool", "Lantern", "SurfaceAppearance", "Trail",
                     "ParticleEmitter", "Beam"):
            self.assertNotIn(gone, code, gone)
        self.assertIn("humanoid.NameDisplayDistance = 0", code)
        self.assertIn("humanoid.HealthDisplayDistance = 0", code)
        self.assertIn("humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None", code)
        spec = r"""
local model = People.build({
  id = "shopkeeper", name = "Marlow", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = 6728405745, pantsId = 11199196921,
  lines = { "Tools, lanterns and a fair price in Shards." },
})
want(model ~= nil, "People.build returns a model")
want(PART_CREATIONS == 0, "build must add no welded Part, got " .. tostring(PART_CREATIONS))
want(model:FindFirstChild("NameBoard") == nil and model:FindFirstChild("BubbleBoard") == nil, "no head boards")
want(model:FindFirstChild("Hair") == nil and model:FindFirstChild("Hat") == nil, "no welded hair or hat")
want(model:FindFirstChild("Apron") == nil and model:FindFirstChild("Stool") == nil, "no welded prop or stool")
local humanoid = model:FindFirstChildOfClass("Humanoid")
want(humanoid.DisplayDistanceType.Name == "None", "no name over the head")
want(humanoid.NameDisplayDistance == 0 and humanoid.HealthDisplayDistance == 0, "name and health distance must be 0")
want(model:GetAttribute("PersonRig") == "R6", "PersonRig attribute")
print("PASS NPC PASS1 R2")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS1 R2", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS1 R2", out)


if __name__ == "__main__":
    unittest.main()
