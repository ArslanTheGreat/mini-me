"""NPC pass 1 round 10: People idles and turns through R6 joint C0 only, no R15 anims/Transform."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round10(unittest.TestCase):
    def test_people_idle_is_c0_only(self) -> None:
        people = H.text(H.BETA / "server" / "People.luau")
        code = H.code_only(people)
        for gone in ("LoadAnimation", "507766666", "507777826", "2506281703", "507770677",
                     "People.ANIM", ".Transform"):
            self.assertNotIn(gone, code, gone)
        self.assertIn("joint.C0", code)
        self.assertIn("animateIdle", code)
        spec = r"""
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = vec(11, 3, 20) } end
    return nil
  end } },
}
local model = People.build({
  id = "queue_one", name = "Ida", role = "queue",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(206, 158, 84),
  trousers = Color3.fromRGB(90, 84, 70), lines = { "The Cutting House opens early. I queue early." },
})
model.Parent = { _children = {} }
local shoulder = model:FindFirstChild("Right Shoulder", true)
local neck = model:FindFirstChild("Neck", true)
local transformBefore = shoulder.Transform
local shoulderBefore = shoulder.C0
local neckBefore = neck.C0
People.stand(model, CFrame.lookAt(Vector3.new(10, 3, 20), Vector3.new(10, 3, 10)))
want(model:FindFirstChild("HumanoidRootPart").Anchored == true, "stander root anchored")
want(#People.tracked == 1, "stander tracked")
fireHeartbeat(0.1)
want(shoulder.C0 ~= shoulderBefore, "idle must move shoulders through C0")
want(neck.C0 ~= neckBefore, "idle must turn the head through C0")
want(shoulder.Transform == transformBefore, "idle must never write Transform")
print("PASS NPC PASS1 R10")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, people, spec, "PASS NPC PASS1 R10", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R10", out)


if __name__ == "__main__":
    unittest.main()
