"""NPC pass 9 round 05: animateIdle skips a destroyed or missing root."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round05(unittest.TestCase):

    def test_idle_missing_root(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local rootPos = nil", idle, path)
            self.assertIn("if entry.root and entry.root.Parent then", idle, path)
            self.assertNotIn("math.abs(nearest.Y - entry.root.Position.Y) <= 4", idle, path)
            self.assertNotIn("local offset = nearest - entry.root.Position", idle, path)
        spec = r"""
local stander = People.build({ id = "shopkeeper", name = "Marlow", role = "shop",
  skin = Color3.fromRGB(226, 184, 148), shirt = Color3.fromRGB(148, 96, 72),
  trousers = Color3.fromRGB(70, 60, 54), lines = { "Tools." } })
stander.Parent = { _children = {} }
local entry = People.stand(stander, CFrame.new(0, 3, 0))
local root = stander:FindFirstChild("HumanoidRootPart")
root:Destroy()
ACTIVE_PLAYERS = {}
fireHeartbeat(0.1)
want(entry.clock > 0, "idle still animates after root removal")
print("PASS NPC PASS9 R5")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec,
                                   "PASS NPC PASS9 R5", "return People")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R5", out)


if __name__ == "__main__":
    unittest.main()
