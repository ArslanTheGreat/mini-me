"""NPC pass 1 round 1: People builds stock blocky R6, never R15."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round01(unittest.TestCase):
    def test_people_builds_stock_r6(self) -> None:
        people = H.code_only(H.text(H.BETA / "server" / "People.luau"))
        town = H.code_only(H.text(H.BETA / "server" / "TownFolk.luau"))
        self.assertIn("Enum.HumanoidRigType.R6", people)
        self.assertNotIn("HumanoidRigType.R15", people)
        self.assertNotIn("rig R15", town)
        self.assertNotIn("built on R15", town)
        spec = r"""
local model = People.build({
  id = "shopkeeper", name = "Marlow", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Tools, lanterns and a fair price in Shards." },
})
want(model ~= nil, "People.build returns a model")
want(CAPTURED_RIG.Name == "R6", "rig type must be R6, got " .. tostring(CAPTURED_RIG and CAPTURED_RIG.Name))
want(model:GetAttribute("PersonRig") == "R6", "PersonRig attribute must be R6")
print("PASS NPC PASS1 R1")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS1 R1", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS1 R1", out)


if __name__ == "__main__":
    unittest.main()
