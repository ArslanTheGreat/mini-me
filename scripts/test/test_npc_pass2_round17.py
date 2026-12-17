"""NPC pass 2 round 17: People.stand crashes on nil and stacks duplicate tracked entries."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round17(unittest.TestCase):
    def test_stand_rejects_nil_and_replaces_existing_tracked_entry(self) -> None:
        spec = r"""
local ok = pcall(function()
  People.stand(nil, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
end)
want(ok, "People.stand(nil, ...) must not error")
local m = People.build({
  id = "stander", name = "Stander", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Standing." },
})
m.Parent = { _children = {} }
local e1 = People.stand(m, CFrame.lookAt(Vector3.new(10, 3, 20), Vector3.new(10, 3, 10)))
want(e1 ~= nil, "first stand returns an entry")
local e2 = People.stand(m, CFrame.lookAt(Vector3.new(12, 3, 20), Vector3.new(12, 3, 10)))
want(e2 ~= nil, "second stand returns an entry")
want(#People.tracked == 1, "re-stand must replace the old tracked entry, got " .. tostring(#People.tracked))
want(People.tracked[1] == e2, "the latest entry is tracked")
want(People.tracked[1].home.Position.X == 12, "the new home is kept")
print("PASS NPC P2 R17")
"""
        h.run_people(spec, "PASS NPC P2 R17")


if __name__ == "__main__":
    unittest.main()
