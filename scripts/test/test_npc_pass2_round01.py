"""NPC pass 2 round 1: People.build crashes on a nil or non-table config."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round01(unittest.TestCase):
    def test_build_rejects_bad_config_without_crashing(self) -> None:
        spec = r"""
local ok, first = pcall(function() return People.build(nil) end)
want(ok, "People.build(nil) must not error: " .. tostring(first))
want(first == nil, "People.build(nil) must return nil")
local ok2, second = pcall(function() return People.build("nope") end)
want(ok2, "People.build(string) must not error: " .. tostring(second))
want(second == nil, "People.build(string) must return nil")
local ok3, third = pcall(function() return People.build({}) end)
want(ok3, "People.build with no id must not error: " .. tostring(third))
want(third == nil, "People.build with no id must return nil")
local good = People.build({
  id = "shopkeeper", name = "Marlow", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = 6728405745, pantsId = 11199196921,
  lines = { "Good ore buys good gear." },
})
want(good ~= nil and good.Name == "Person_shopkeeper", "a valid config still builds")
print("PASS NPC P2 R01")
"""
        h.run_people(spec, "PASS NPC P2 R01")


if __name__ == "__main__":
    unittest.main()
