"""NPC pass 14 round 04: People heartbeat sanitizes a corrupt walker pause timer"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round04(unittest.TestCase):

    def test_heartbeat_pause_guard(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("RunService.Heartbeat:Connect"):code.index("People.tracked = tracked")]
            self.assertIn('if type(entry.pause) ~= "number" or entry.pause ~= entry.pause or math.abs(entry.pause) == math.huge then', block, path)
            self.assertIn("entry.pause = 0", block, path)
            self.assertLess(block.index("entry.pause = 0"), block.index("if (entry.pause or 0) > 0 then"), path)


if __name__ == "__main__":
    unittest.main()
