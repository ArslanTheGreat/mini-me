"""Target 1 page opens with no art and draws the canonical 43 from Roster.all."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_page_open_canonical_43(self) -> None:
        src = read(CLIENT)
        doc = report_text(self)
        open_fn = between(src, "local function openPage()", "local function reflowVisibleDetail()")
        draw_fn = between(src, "function drawPageNow()", "local order = 0")
        self.assertIn("page.Visible = true", open_fn)
        self.assertIn("drawPageNow()", open_fn)
        self.assertLess(open_fn.index("page.Visible = true"), open_fn.index("drawPageNow()"))
        self.assertIn("for _, row in ipairs(Roster.all) do", draw_fn)
        self.assertIn("table.insert(canonical, merged)", draw_fn)
        self.assertIn("girls = canonical", draw_fn)
        self.assertEqual(len(roster_rows()), 43)
        self.assertIn("open page", doc.lower())
        self.assertIn("no error", doc.lower())
        self.assertIn("no blank card", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
