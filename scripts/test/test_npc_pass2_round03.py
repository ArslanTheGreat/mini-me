"""NPC pass 2 round 3: idle head look-at uses the player offset and yaws around Y only."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round03(unittest.TestCase):
    def test_idle_head_yaw_axis_and_offset(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local offset = nearest - rootPos", code, path)
            self.assertIn("CFrame.Angles(0, entry.headYaw or 0, 0)", code, path)
            self.assertNotIn("CFrame.Angles(0, 0, entry.headYaw or 0)", code, path)
        spec = r"""
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = vec(13, 3, 20) } end
    return nil
  end } },
}
local model = People.build({
  id = "queue_one", name = "Ida", role = "queue",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(206, 158, 84),
  trousers = Color3.fromRGB(90, 84, 70), lines = { "The Cutting House opens early. I queue early." },
})
model.Parent = { _children = {} }
People.stand(model, CFrame.lookAt(Vector3.new(10, 3, 20), Vector3.new(10, 3, 10)))
fireHeartbeat(0.1)
local neck = model:FindFirstChild("Neck", true)
want(neck.C0.RY ~= nil and math.abs(neck.C0.RY) > 0.01, "head must yaw around Y, got RY " .. tostring(neck.C0.RY))
want(neck.C0.RZ == nil or math.abs(neck.C0.RZ) < 0.0001, "head must not roll around Z, got RZ " .. tostring(neck.C0.RZ))
print("PASS NPC PASS2 R3")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS2 R3", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R3", out)


if __name__ == "__main__":
    unittest.main()
