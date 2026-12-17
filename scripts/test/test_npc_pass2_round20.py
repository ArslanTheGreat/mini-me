"""NPC pass 2 round 20: People heartbeat accepts NaN, infinite and negative dt."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round20(unittest.TestCase):
    def test_heartbeat_ignores_non_finite_and_negative_dt(self) -> None:
        spec = r"""
local m = People.build({
  id = "idler", name = "Idler", role = "test",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Standing." },
})
m.Parent = { _children = {} }
People.stand(m, CFrame.lookAt(Vector3.new(10, 3, 20), Vector3.new(10, 3, 10)))
local neck = m:FindFirstChild("Neck", true)
local shoulder = m:FindFirstChild("Right Shoulder", true)
local beforeN, beforeS = neck.C0, shoulder.C0
for _, bad in ipairs({ 0 / 0, math.huge, -math.huge, -1 }) do
  local ok = pcall(function() fireHeartbeat(bad) end)
  want(ok, "heartbeat must not error on dt " .. tostring(bad))
  want(neck.C0 == beforeN, "bad dt " .. tostring(bad) .. " must not write the neck C0")
  want(shoulder.C0 == beforeS, "bad dt " .. tostring(bad) .. " must not write the shoulder C0")
end
fireHeartbeat(0.1)
want(neck.C0 ~= beforeN or shoulder.C0 ~= beforeS, "a valid heartbeat still animates through C0")
print("PASS NPC P2 R20")
"""
        h.run_people(spec, "PASS NPC P2 R20")


if __name__ == "__main__":
    unittest.main()
