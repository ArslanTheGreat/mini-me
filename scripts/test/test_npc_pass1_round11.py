"""NPC pass 1 round 11: People.walkLoop guards waypoints/speed and walks through R6 C0 only."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round11(unittest.TestCase):
    def test_walker_guards_and_c0_gait(self) -> None:
        code = H.code_only(H.text(H.BETA / "server" / "People.luau"))
        for gone in ("LoadAnimation", ".Transform"):
            self.assertNotIn(gone, code, gone)
        self.assertIn("if type(waypoints) ~= \"table\" or #waypoints < 2 then", code)
        self.assertIn("animateWalk", code)
        self.assertIn("joint.C0", code)
        self.assertIn("safeWalkSpeed", code)
        self.assertIn("first two waypoints", code.lower())
        spec = r"""
local walker = People.build({
  id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), shirtId = 23784268, pantsId = 5346881935,
  lines = { "Fine day in Wellmouth. Dry, for once." },
})
walker.Parent = { _children = {} }
want(People.walkLoop(walker, { Vector3.new(0, 3, 0) }, 4.5) == nil, "one waypoint must return nil")
want(People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(0, 3, 0) }, 4.5) == nil, "identical first two waypoints must return nil")
want(People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(0/0, 3, 0) }, 4.5) == nil, "non-finite waypoint must return nil")
local hip = walker:FindFirstChild("Left Hip", true)
local hipBefore = hip.C0
local transformBefore = hip.Transform
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "two good waypoints start a walker")
local root = walker:FindFirstChild("HumanoidRootPart")
want(root.Anchored == false, "walker root must be unanchored")
root.AssemblyLinearVelocity = vec(5, 0, 0)
fireHeartbeat(0.2)
want(hip.C0 ~= hipBefore, "walker legs must swing through C0")
want(hip.Transform == transformBefore, "walker must never write Transform")
want(#MOVES >= 1, "walker must call Humanoid:MoveTo")
want(#People.tracked == 1, "walker tracked")
print("PASS NPC PASS1 R11")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS1 R11", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R11", out)


if __name__ == "__main__":
    unittest.main()
