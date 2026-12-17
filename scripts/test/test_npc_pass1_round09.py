"""NPC pass 1 round 9: People.place puts R6 feet on the floor and guards bad roots/floors."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round09(unittest.TestCase):
    def test_people_place_uses_r6_legs_and_guards(self) -> None:
        people = H.text(H.BETA / "server" / "People.luau")
        code = H.code_only(people)
        place = code[code.index("local function place"):code.index("People.place = place")]
        self.assertIn('"Left Leg"', place)
        self.assertIn('"Right Leg"', place)
        self.assertIn('IsA("BasePart")', place)
        self.assertIn("finite(fx)", place)
        self.assertIn("finite(fy)", place)
        self.assertIn("math.abs(hit.Position.Y - fy) <= 4", place)
        self.assertIn("RespectCanCollide = true", place)
        spec = r"""
local model = People.build({
  id = "sitter", name = "Ottilie", role = "sit",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Good spot to watch the Deep Well." },
})
model.Parent = { _children = {} }
local root = model:FindFirstChild("HumanoidRootPart")
People.place(model, CFrame.new(10, 5, 20))
want(math.abs(root.CFrame.Y - 8) < 0.001, "R6 feet must land on y=5, root got " .. tostring(root.CFrame.Y))
local before = root.CFrame.Y
People.place(model, CFrame.new(0/0, 5, 20))
want(root.CFrame.Y == before, "non-finite floor must be ignored")
print("PASS NPC PASS1 R9")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, people, spec, "PASS NPC PASS1 R9", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R9", out)


if __name__ == "__main__":
    unittest.main()
