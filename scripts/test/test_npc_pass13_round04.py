"""NPC pass 13 round 04: People.blinkEyes requires finite eye width and height"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round04(unittest.TestCase):

    def test_blink_eye_finite(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function blinkEyes"):code.index("local function faceOn")]
            self.assertIn("local w = finite(eye.width) and eye.width or 0.1", block, path)
            self.assertIn("local h = finite(eye.height) and eye.height or 0.14", block, path)
            self.assertIn("eye.frame.Size = UDim2.fromScale(w, if shut then 0.02 else h)", block, path)
            self.assertNotIn("eye.frame.Size = UDim2.fromScale(eye.width, if shut then 0.02 else eye.height)", block, path)


if __name__ == "__main__":
    unittest.main()
