"""Target 1 party edge can show every one of the 43 girls as a companion."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_all_43_party_edge(self) -> None:
        src = read(CLIENT)
        doc = report_text(self)
        edge = between(src, "local function drawEdge()", "-- ---------------------------------------------------------------- the collection page")
        self.assertIn("for i = 2, #party do", edge)
        self.assertIn("local g = girlById(party[i])", edge)
        self.assertIn("CardArt.draw(inner, CardArt.byId[girl.id] or girl", edge)
        self.assertIn("openDetail(girl)", edge)
        self.assertIn("slot.Size = UDim2.fromOffset(CardArt.W, CardArt.H)", edge)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        girls = report_girls(doc)
        self.assertEqual(set(girls), {r["id"] for r in rows})
        for row in rows:
            self.assertIn("edge OK", girls[row["id"]])
        self.assertIn("party edge", doc.lower())
        self.assertIn("every girl one by one", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
