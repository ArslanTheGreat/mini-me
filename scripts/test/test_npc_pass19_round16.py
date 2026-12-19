"""NPC pass 19 round 16: TalkBox.panelOpen guards the snipe frame lookup inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round16(unittest.TestCase):

    def test_panel_open_snipe_lookup_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function panelOpen(): boolean"):code.index("local function bindRemote")]
            self.assertIn("local okFind, frame = pcall(function()", block, path)
            self.assertIn("snipe:FindFirstChild(name, true)", block, path)
            self.assertIn("if okFind and frame then", block, path)
            self.assertIn('return frame:IsA("GuiObject")', block, path)
            self.assertNotIn("local frame = snipe:FindFirstChild(name, true)", block, path)


if __name__ == "__main__":
    unittest.main()
