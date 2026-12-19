"""NPC pass 19 round 06: People heartbeat reads the HG_TalkHold attribute inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round06(unittest.TestCase):

    def test_heartbeat_talk_hold_read_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            self.assertIn("local okHold, hold = pcall(function()", beat, path)
            self.assertIn('return entry.model:GetAttribute("HG_TalkHold")', beat, path)
            self.assertIn("if not okHold then", beat, path)
            self.assertIn("finite(hold) and hold > os.clock()", beat, path)
            self.assertNotIn('local hold = entry.model:GetAttribute("HG_TalkHold")', beat, path)


if __name__ == "__main__":
    unittest.main()
