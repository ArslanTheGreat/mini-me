"""NPC pass 18 round 20: TalkBox.watch guards the WalkSpeed reads and write inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round20(unittest.TestCase):

    def test_watch_walk_speed_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function watch()"):code.index('remote = ReplicatedStorage:WaitForChild("HG_Talk", 30)')]
            self.assertIn("local okSpeed, speed = pcall(function()", block, path)
            self.assertIn("return hum.WalkSpeed", block, path)
            self.assertIn('if okSpeed and type(speed) == "number" and speed == speed', block, path)
            self.assertIn("if hum and not riding then\n\t\tpcall(function()\n\t\t\tif hum.WalkSpeed ~= 0 then\n\t\t\t\thum.WalkSpeed = 0", block, path)
            self.assertNotIn('if type(hum.WalkSpeed) == "number" and hum.WalkSpeed == hum.WalkSpeed', block, path)


if __name__ == "__main__":
    unittest.main()
