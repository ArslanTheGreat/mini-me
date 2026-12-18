"""NPC pass 2 round 5: walkers pause instead of walking through a nearby player."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round05(unittest.TestCase):
    def test_walker_pauses_for_nearby_player(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("entry.pause", code, path)
            self.assertIn("best < 4", code, path)
            self.assertIn("MoveTo(anchor)", code, path)
        spec = r"""
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = vec(0, 3, 0) } end
    return nil
  end } },
}
local walker = People.build({
  id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), shirtId = 23784268, pantsId = 5346881935,
  lines = { "Fine day in Wellmouth. Dry, for once." },
})
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
local before = #MOVES
fireHeartbeat(0.1)
want(#MOVES > before, "walker must stop for a nearby player")
want(entry.pause ~= nil and entry.pause > 0, "pause timer must be set")
local last = MOVES[#MOVES]
want(math.abs(last.X) < 0.01 and math.abs(last.Z) < 0.01, "stop target must be the current spot")
print("PASS NPC PASS2 R5")
"""
        code_run, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS2 R5", "return People")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R5", out)


if __name__ == "__main__":
    unittest.main()
