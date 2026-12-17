"""NPC pass 8 round 07: equal-name walkers still keep apart"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass8Round07(unittest.TestCase):

    def test_equal_name_walkers(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local walkerSeq = 0", code, path)
            self.assertIn("seq = walkerSeq", code, path)
            self.assertIn("other.seq or 0", code, path)
            self.assertIn("other.model.Name < entry.model.Name", code, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local function make()
  local w = People.build({ id = "walker", name = "Walker", role = "walk",
    skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
    trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
  w.Parent = { _children = {} }
  return w
end
local a = make()
local b = make()
want(a.Name == "Person_walker" and b.Name == "Person_walker", "same model name")
local ea = People.walkLoop(a, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
local eb = People.walkLoop(b, { Vector3.new(2, 3, 0), Vector3.new(12, 3, 0) }, 4.5)
fireHeartbeat(0.1)
want(eb.pause ~= nil and eb.pause > 0,
  "trailing equal-name walker pauses, got " .. tostring(eb.pause))
want(ea.pause == nil or ea.pause <= 0,
  "lead equal-name walker keeps moving, got " .. tostring(ea.pause))
print("PASS NPC PASS8 R7")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS8 R7", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R7", out)


if __name__ == "__main__":
    unittest.main()
