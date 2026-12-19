"""NPC pass 12 round 20: DeepWell.spawnGirls skips a girl with no spot offset"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round20(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function spawnGirls"):code.index("function DeepWell.pulse")]
            self.assertIn("local offset = spots[girl.id]", block, path)
            self.assertIn("if not offset then", block, path)
            self.assertIn("local spot = DeepWell.PORTAL + offset", block, path)
            self.assertNotIn("local spot = DeepWell.PORTAL + spots[girl.id]", block, path)


if __name__ == "__main__":
    unittest.main()
