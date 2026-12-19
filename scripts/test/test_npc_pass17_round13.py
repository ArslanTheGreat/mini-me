"""NPC pass 17 round 13: TalkBox.watch guards the layout calls inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round13(unittest.TestCase):

    def test_watch_layout_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            watch = code[code.index("local function watch"):code.index("remote = ReplicatedStorage:WaitForChild")]
            block = watch[watch.index("local vp = viewport()"):]
            self.assertIn("local okLayout, mine, bar, guide, bag = pcall(function()", block, path)
            self.assertIn("return HudLayout.talkBox(vp), HudLayout.bottomBar(vp).row, HudLayout.guideRect(), HudLayout.bagRect(vp, HudLayout.BAG_PANEL_H)", block, path)
            self.assertIn("if not okLayout then", block, path)
            self.assertIn("local okClear, clear = pcall(function()", block, path)
            self.assertIn("if okClear then", block, path)


if __name__ == "__main__":
    unittest.main()
