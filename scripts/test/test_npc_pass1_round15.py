"""NPC pass 1 round 15: a humanoid that appears after the talk box opens gets its walk back."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round15(unittest.TestCase):
    def test_talkbox_saves_late_humanoid_walk_speed(self) -> None:
        src = H.text(H.BETA / "client" / "TalkBox.luau")
        code = H.code_only(src)
        self.assertIn("if hum and not savedHumanoid and not riding then", code)
        watch = code[code.index("local function watch()"):code.index('remote = ReplicatedStorage:WaitForChild("HG_Talk"')]
        self.assertIn("if hum and not savedHumanoid and not riding then", watch)
        # Pass 18 source commit a8b8ad584: watch reads the late Humanoid WalkSpeed inside pcall.
        self.assertIn("local okSpeed, speed = pcall(function()", watch)
        self.assertIn("return hum.WalkSpeed", watch)
        self.assertIn("savedWalk = speed", watch)
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Tools, lanterns and a fair price in Shards." })
want(box.Visible == true, "box opens with no character")
TalkBox.hide()
player.Character = nil
talkRemote.OnClientEvent:Fire("Marlow", { "Tools, lanterns and a fair price in Shards." })
want(box.Visible == true, "box opens before the humanoid exists")
local hum2 = { WalkSpeed = 16, Parent = true }
local char2 = { FindFirstChildOfClass = function(_, c) if c == "Humanoid" then return hum2 end return nil end }
player.Character = char2
heartbeat:Fire()
want(hum2.WalkSpeed == 0, "the new humanoid is stopped while the box is open")
TalkBox.hide()
want(hum2.WalkSpeed == 16, "the new humanoid gets its walk speed back, got " .. tostring(hum2.WalkSpeed))
print("PASS NPC PASS1 R15")
"""
        code_run, out = H.run_luau(H.talkbox_shim(), src, spec, "PASS NPC PASS1 R15", "return TalkBox")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS1 R15", out)


if __name__ == "__main__":
    unittest.main()
