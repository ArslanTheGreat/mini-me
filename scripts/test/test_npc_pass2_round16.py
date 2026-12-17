"""NPC pass 2 round 16: TalkBox watch freezes a humanoid that appears after the box opened."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h
from scripts.test import test_map_pass4_round5 as base


class NpcPass2Round16(unittest.TestCase):
    def test_new_humanoid_speed_is_saved_and_returned(self) -> None:
        spec = r"""
player.Character = nil
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box.Visible == true, "box opens even with no humanoid yet")
local newHum = { WalkSpeed = 24, Parent = true }
player.Character = { FindFirstChildOfClass = function(_, c) if c == "Humanoid" then return newHum end return nil end }
heartbeat:Fire()
want(newHum.WalkSpeed == 0, "talk still stops the new humanoid while open")
TalkBox.hide()
want(newHum.WalkSpeed == 24, "closing restores the speed of a humanoid that appeared after open, got " .. tostring(newHum.WalkSpeed))
print("PASS NPC P2 R16")
"""
        h.run_talkbox(spec, "PASS NPC P2 R16", base.SHIM)


if __name__ == "__main__":
    unittest.main()
