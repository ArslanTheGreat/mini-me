"""NPC pass 10 round 01: People.build rejects a colour with a non-finite channel."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round01(unittest.TestCase):

    def test_valid_colour_checks_all_channels(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function validColour"):code.index("local MAX_CLOTHING_ID")]
            self.assertIn("return value.R, value.G, value.B", block, path)
            self.assertIn("finite(r) and finite(g) and finite(b)", block, path)
            self.assertNotIn("finite(channel)", block, path)


if __name__ == "__main__":
    unittest.main()
