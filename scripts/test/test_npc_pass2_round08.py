"""NPC pass 2 round 8: placement clearance box fits a full R6 body with arms, not a tiny core."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round08(unittest.TestCase):
    def test_clearance_box_fits_r6_body(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            clear = code[code.index("local function clearAt"):code.index("local doors")]
            self.assertIn("Vector3.new(4.2, 4.8, 4.2)", clear, path)
            self.assertNotIn("Vector3.new(2.4, 4.2, 2.4)", code, path)


if __name__ == "__main__":
    unittest.main()
