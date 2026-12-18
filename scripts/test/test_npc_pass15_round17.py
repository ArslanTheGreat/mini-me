"""NPC pass 15 round 17: TalkBox.viewport wraps the camera ViewportSize read in pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round17(unittest.TestCase):

    def test_viewport_camera_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function viewport"):code.index("local function tooLong")]
            self.assertIn("local okSize, size = pcall(function()", block, path)
            self.assertIn("return workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize or nil", block, path)
            self.assertIn("if not okSize or size == nil then", block, path)
            self.assertNotIn("local size = camera and camera.ViewportSize or Vector2.new(1280, 720)", block, path)


if __name__ == "__main__":
    unittest.main()
