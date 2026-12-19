"""NPC pass 16 round 04: People heartbeat reads model:GetPivot inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round04(unittest.TestCase):

    def test_heartbeat_pivot_pcall(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local okPivot, pivot = pcall(function()", code, path)
            self.assertIn("return model:GetPivot()", code, path)
            self.assertIn("local pos = okPivot and pivot and pivot.Position", code, path)


if __name__ == "__main__":
    unittest.main()
