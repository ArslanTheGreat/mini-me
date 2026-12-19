"""NPC pass 9 round 17: TalkBox.stopWalk refreshes a stale saved humanoid."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round17(unittest.TestCase):

    def test_stopwalk_new_body(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            stop = code[code.index("local function stopWalk"):code.index("local function giveWalkBack")]
            self.assertIn("if not savedHumanoid or savedHumanoid ~= hum then", stop, path)
            self.assertIn("savedWalk = nil", stop, path)
            self.assertLess(stop.index("if not savedHumanoid or savedHumanoid ~= hum then"),
                            stop.index("if hum.WalkSpeed ~= 0 then"), path)
        spec = r"""
local hum1 = { WalkSpeed = 16, Parent = true }
player.Character = { FindFirstChildOfClass = function(_, c) if c == "Humanoid" then return hum1 end return nil end }
talkRemote.OnClientEvent:Fire("Marlow", { "Hello." })
want(hum1.WalkSpeed == 0, "first body stopped")
local hum2 = { WalkSpeed = 20, Parent = true }
player.Character = { FindFirstChildOfClass = function(_, c) if c == "Humanoid" then return hum2 end return nil end }
talkRemote.OnClientEvent:Fire("Marlow", { "Hello again." })
want(hum2.WalkSpeed == 0, "second body stopped while box open")
TalkBox.hide()
want(hum2.WalkSpeed == 20, "second body gets its own speed back, got " .. tostring(hum2.WalkSpeed))
print("PASS NPC PASS9 R17")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec,
                                   "PASS NPC PASS9 R17", "return TalkBox")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R17", out)


if __name__ == "__main__":
    unittest.main()
