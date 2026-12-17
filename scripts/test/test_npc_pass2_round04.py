"""NPC pass 2 round 4: walk gait swings hips and shoulders forward around X, not sideways."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round04(unittest.TestCase):
    def test_walk_gait_pitch_axis(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("CFrame.Angles(swing * amp, 0, 0)", code, path)
            self.assertIn("CFrame.Angles(-swing * amp, 0, 0)", code, path)
            self.assertNotIn("CFrame.Angles(0, 0, swing * amp)", code, path)
            self.assertNotIn("CFrame.Angles(0, 0, -swing * amp)", code, path)
        spec = r"""
local walker = People.build({
  id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), shirtId = 23784268, pantsId = 5346881935,
  lines = { "Fine day in Wellmouth. Dry, for once." },
})
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
local root = walker:FindFirstChild("HumanoidRootPart")
root.AssemblyLinearVelocity = vec(5, 0, 0)
fireHeartbeat(0.2)
local hip = walker:FindFirstChild("Left Hip", true)
want(hip.C0.RX ~= nil and math.abs(hip.C0.RX) > 0.01, "legs must swing around X, got RX " .. tostring(hip.C0.RX))
want(hip.C0.RZ == nil or math.abs(hip.C0.RZ) < 0.0001, "legs must not roll around Z, got RZ " .. tostring(hip.C0.RZ))
local shoulder = walker:FindFirstChild("Left Shoulder", true)
want(shoulder.C0.RX ~= nil and math.abs(shoulder.C0.RX) > 0.01, "arms must swing around X, got RX " .. tostring(shoulder.C0.RX))
print("PASS NPC PASS2 R4")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS2 R4", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R4", out)


if __name__ == "__main__":
    unittest.main()
