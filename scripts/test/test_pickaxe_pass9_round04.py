"""Pass 9 round 4: the no-pick notice stays off an open HUD panel and repaints when it closes."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round04Test(unittest.TestCase):
    def test_notice_respects_edge_menu(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function edgeMenuOpen(): boolean"):code.index("player.CameraMode = Enum.CameraMode.Classic")]
        refresh = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        tail = code[code.index('player:GetAttributeChangedSignal("BETA_Pick")'):]
        self.assertIn('local mode = gui:GetAttribute("EdgeMenu")', helper)
        self.assertIn('return mode ~= nil and mode ~= false and mode ~= ""', helper)
        self.assertIn("notice.Visible = tool == nil and not inBag and tierNow() > 0 and os.clock() >= noticeMutedUntil", refresh)
        self.assertIn("if edgeMenuOpen() then", refresh)
        self.assertLess(refresh.index("notice.Visible = tool == nil and not inBag and tierNow() > 0 and os.clock() >= noticeMutedUntil"), refresh.index("if edgeMenuOpen() then"))
        self.assertIn("notice.Visible = false", refresh[refresh.index("if edgeMenuOpen() then"):])
        self.assertIn('gui:GetAttributeChangedSignal("EdgeMenu"):Connect(function()', tail)
        self.assertIn("task.defer(refresh)", tail)


if __name__ == "__main__":
    unittest.main()
