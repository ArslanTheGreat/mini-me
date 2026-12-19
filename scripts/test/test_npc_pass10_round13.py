"""NPC pass 10 round 13: TalkBox.say caps the number of input lines it scans."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round13(unittest.TestCase):

    def test_say_scan_cap(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local MAX_SCAN = 60", code, path)
            say = code[code.index("function TalkBox.say"):code.index("build()\nplace()")]
            self.assertIn("local scan = math.min(#lines, MAX_SCAN)", say, path)
            self.assertIn("for index = 1, scan do", say, path)
            self.assertNotIn("for index = 1, #lines do", say, path)


if __name__ == "__main__":
    unittest.main()
