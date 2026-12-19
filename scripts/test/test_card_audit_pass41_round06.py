"""Card audit pass 41 round 06: shown() accepts a visible GuiObject parent as well as ScreenGui."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import COMP, read


class T(unittest.TestCase):
    def test_shown_parent_guard(self) -> None:
        src = read(COMP)
        block = src[src.index("local function shown(guiName: string, childName: string): boolean"):src.index("if shown(\"VillageReveal\"")]
        self.assertIn('local parentOk = (parent:IsA("ScreenGui") and parent.Enabled ~= false) or (parent:IsA("GuiObject") and parent.Visible == true)', block)
        self.assertIn("if not parentOk then", block)
        self.assertIn("return false", block)
        self.assertIn("child.Visible == true", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
