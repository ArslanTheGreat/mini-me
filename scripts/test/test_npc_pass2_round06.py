"""NPC pass 2 round 6: stuck walker recovery re-places on the floor instead of a blind teleport."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round06(unittest.TestCase):
    def test_stuck_walker_uses_safe_place(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            # Map pass 19 round 19 (37c53c6c): stuck recovery uses a finite flatUnit and an explicit root
            # CFrame instead of place().
            self.assertNotIn("root.CFrame = CFrame.new(step, target)", code, path)
            self.assertIn("entry.root.CFrame = CFrame.new(step, Vector3.new(target.X, target.Y, target.Z))", code, path)
            self.assertIn("Vector3.new(here.X + flatUnit.X * 4", code, path)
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
for _ = 1, 100 do
  fireHeartbeat(0.1)
end
local root = walker:FindFirstChild("HumanoidRootPart")
want(type(root.CFrame.X) == "number" and root.CFrame.X == root.CFrame.X, "root X stays finite after recovery")
want(type(root.CFrame.Z) == "number" and root.CFrame.Z == root.CFrame.Z, "root Z stays finite after recovery")
print("PASS NPC PASS2 R6")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS2 R6", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R6", out)


if __name__ == "__main__":
    unittest.main()
