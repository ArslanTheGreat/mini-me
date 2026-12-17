"""NPC pass 7 round 19: walker speed above the limit clamps to 24"""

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


class NpcPass7Round19(unittest.TestCase):

    def test_high_speed_clamp(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("return math.min(speed, 24)", code, path)
        spec = r"""
local fast = People.build({ id = "walker_fast", name = "Fast", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
fast.Parent = { _children = {} }
local fe = People.walkLoop(fast, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 30)
want(fe ~= nil, "fast walker starts")
want(fast:FindFirstChildOfClass("Humanoid").WalkSpeed == 24, "high speed clamps to 24, got " .. tostring(fast:FindFirstChildOfClass("Humanoid").WalkSpeed))
local slow = People.build({ id = "walker_slow", name = "Slow", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
slow.Parent = { _children = {} }
People.walkLoop(slow, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 0)
want(slow:FindFirstChildOfClass("Humanoid").WalkSpeed == 5, "zero speed falls back to 5")
print("PASS NPC PASS7 R19")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS7 R19", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R19", out)


if __name__ == "__main__":
    unittest.main()
