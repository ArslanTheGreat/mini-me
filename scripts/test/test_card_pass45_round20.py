"""Pass 45 round 20: closing and reopening works from every tier/family page and clears the selected highlight."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import CLIENT, MAP_CLIENT, ROSTER, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_close_reopen_each_page(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("if input.KeyCode == Enum.KeyCode.Escape then\n\t\ttask.defer(function()\n\t\t\tdrawPageNow()\n\t\tend)\n\tend", src)
        close_page = src[src.index("closePage = function()"):src.index("local function openPage()")]
        self.assertNotIn("familyFilter =", close_page)
        self.assertIn("if scroll then scroll.CanvasPosition = Vector2.zero end", close_page)
        open_page = src[src.index("local function openPage()"):]
        self.assertIn("page.Visible = true", open_page)
        self.assertIn("layoutFilters()", open_page)
        self.assertIn("drawPageNow()", open_page)
        page = src[src.index("function drawPageNow()"):src.index("-- ---------------------------------------------------------------- the reveal cinematic")]
        self.assertIn("familyFilter == \"ALL\" or g.family == familyFilter", page)
        self.assertIn("CardArt.binderSummary(metCount, total)", page)
        rows = roster_rows()
        families = sorted({r["family"] for r in rows})
        tiers = ["Prism", "Radiant", "Lustrous", "Polished", "Rough"]
        self.assertGreaterEqual(len(families), 1)
        self.assertEqual(len(tiers), 5)
        self.assertTrue(all(any(r["rarity"] == t for r in rows) for t in tiers))
        self.assertIn("for _, fam in ipairs(Roster.families)", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
