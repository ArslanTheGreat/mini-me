"""NPC pass 2 round 2: People.build accepts infinite and fractional catalog clothing ids."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round02(unittest.TestCase):
    def test_build_only_sets_whole_finite_catalog_ids(self) -> None:
        spec = r"""
local bad = People.build({
  id = "bad_ids", name = "Bad Ids", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = math.huge, pantsId = 1.5,
  lines = { "Bad ids must not reach the catalog." },
})
want(bad ~= nil, "bad catalog ids must be ignored, not fail the build")
want(CAPTURED_DESC.Shirt == nil, "infinite shirt id must not set Shirt, got " .. tostring(CAPTURED_DESC.Shirt))
want(CAPTURED_DESC.Pants == nil, "fractional pants id must not set Pants, got " .. tostring(CAPTURED_DESC.Pants))
local bad2 = People.build({
  id = "nan_ids", name = "Nan Ids", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = 0 / 0, pantsId = -math.huge,
  lines = { "Nan ids must not reach the catalog." },
})
want(bad2 ~= nil, "NaN and negative infinite ids must be ignored")
want(CAPTURED_DESC.Shirt == nil and CAPTURED_DESC.Pants == nil, "NaN and -inf ids must not be set")
local good = People.build({
  id = "good_ids", name = "Good Ids", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = 6728405745, pantsId = 11199196921,
  lines = { "Good ids still dress the rig." },
})
want(good ~= nil, "valid config builds")
want(CAPTURED_DESC.Shirt == 6728405745 and CAPTURED_DESC.Pants == 11199196921, "whole catalog ids still set")
print("PASS NPC P2 R02")
"""
        h.run_people(spec, "PASS NPC P2 R02")


if __name__ == "__main__":
    unittest.main()
