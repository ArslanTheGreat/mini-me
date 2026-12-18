"""NPC pass 16 round 14: Guidance.publishDaily guards a non-table daily slot"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round14(unittest.TestCase):

    def test_publish_daily_slot(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function publishDaily"):code.index("local function publish(")]
            self.assertIn('if type(s.daily) ~= "table" then', block, path)
            self.assertIn("local slot = s.daily[index]", block, path)
            self.assertIn('if type(slot) ~= "table" then', block, path)


if __name__ == "__main__":
    unittest.main()
