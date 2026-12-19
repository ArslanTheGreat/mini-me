"""NPC pass 12 round 03: People.animateIdle checks head-look local point before atan2"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round03(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("if localPoint and finite(localPoint.X) and finite(localPoint.Z) then", block, path)
            self.assertIn("wantedYaw = math.clamp(math.atan2(-localPoint.X, -localPoint.Z), -0.9, 0.9)", block, path)


if __name__ == "__main__":
    unittest.main()
