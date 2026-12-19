"""NPC pass 9 round 04: heartbeat ignores a malformed player root."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round04(unittest.TestCase):

    def test_bad_player_root_skipped(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            self.assertIn("local pos = hrp and hrp.Position", beat, path)
            self.assertIn("finite(pos.X) and finite(pos.Y) and finite(pos.Z)", beat, path)
            self.assertNotIn("(hrp.Position - anchor).Magnitude", beat, path)
        spec = r"""
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { Position = nil } end
    return nil
  end } },
}
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
fireHeartbeat(0.1)
want(entry.clock > 0, "walker still animates with a malformed player root")
print("PASS NPC PASS9 R4")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec,
                                   "PASS NPC PASS9 R4", "return People")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R4", out)


if __name__ == "__main__":
    unittest.main()
