"""NPC pass 1 round 3: all nine folk wear verified public classic Shirt/Pants ids."""

from __future__ import annotations

import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round03(unittest.TestCase):
    def test_townfolk_use_classic_catalog_clothing(self) -> None:
        town = H.text(H.BETA / "server" / "TownFolk.luau")
        folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
        shirts = [int(v) for v in re.findall(r"shirtId = (\d+)", folk)]
        pants = [int(v) for v in re.findall(r"pantsId = (\d+)", folk)]
        self.assertEqual(9, len(shirts), "all nine folk need a classic shirt id")
        self.assertEqual(9, len(pants), "all nine folk need a classic pants id")
        self.assertTrue(set(shirts) <= H.SHIRTS, sorted(set(shirts) - H.SHIRTS))
        self.assertTrue(set(pants) <= H.PANTS, sorted(set(pants) - H.PANTS))
        people = H.text(H.BETA / "server" / "People.luau")
        self.assertIn("desc.Shirt = math.floor(cfg.shirtId)", people)
        self.assertIn("desc.Pants = math.floor(cfg.pantsId)", people)
        spec = r"""
local model = People.build({
  id = "shopkeeper", name = "Marlow", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = 6728405745, pantsId = 11199196921,
  lines = { "Tools, lanterns and a fair price in Shards." },
})
want(model ~= nil, "People.build returns a model")
want(CAPTURED_DESC.Shirt == 6728405745 and CAPTURED_DESC.Pants == 11199196921, "classic ids set on the description")
want(CAPTURED_DESC.HeightScale == 1 and CAPTURED_DESC.BodyTypeScale == 0, "stock R6 scale")
print("PASS NPC PASS1 R3")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, people, spec, "PASS NPC PASS1 R3", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS1 R3", out)


if __name__ == "__main__":
    unittest.main()
