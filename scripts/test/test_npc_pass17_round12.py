"""NPC pass 17 round 12: TalkBox.stopWalk reads the Humanoid WalkSpeed inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round12(unittest.TestCase):

    def test_stopwalk_walkspeed_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            stop = code[code.index("local function stopWalk"):code.index("local function giveWalkBack")]
            self.assertIn("local okSpeed, speed = pcall(function()", stop, path)
            self.assertIn("return hum.WalkSpeed", stop, path)
            self.assertIn("if okSpeed and type(speed) == \"number\"", stop, path)
            self.assertIn("pcall(function()\n\t\tif hum.WalkSpeed ~= 0 then", stop, path)
            self.assertNotIn("if type(hum.WalkSpeed) == \"number\"", stop, path)


if __name__ == "__main__":
    unittest.main()
