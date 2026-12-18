"""World pass 8 round 8: TalkBox.hide must return before touching box attributes when box is nil."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TalkBox.luau"


class T(unittest.TestCase):
    def test_hide_guards_missing_box(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function TalkBox.hide()"):s.index("local function build()")]
            self.assertTrue(block.startswith("function TalkBox.hide()\n\tif not box then\n\t\treturn\n\tend\n"), str(p))
            for phrase in ("giveWalkBack()", 'box:SetAttribute("TalkOpen", false)', 'box:SetAttribute("TalkLines", 0)',
                           'box:SetAttribute("TalkWho", "")', 'box:SetAttribute("TalkText", "")'):
                self.assertIn(phrase, block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
