"""Filter switch path and filtered subset"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_filter_switch(self) -> None:
        doc_text(self)
        e2e_text(self)
        cl = read(CLIENT)
        for token in ('filterBar.Name = "Filters"', 'tierBar.Name = "Tier filters"', "familyFilter = name", "tierFilter = name", "scrollTopForFilter()", "countLabel:SetAttribute(\"FamilyFilter\", familyFilter)", "countLabel:SetAttribute(\"TierFilter\", tierFilter)"):
            self.assertIn(token, cl, token)
        rows = roster_rows()
        target = target_row(rows)
        fam = target["family"]
        shifted = [r for r in rows if r["family"] == fam]
        self.assertIn(target, shifted)
        self.assertLess(len(shifted), len(rows))
        r = e2e_run()
        self.assertIn("STEP 3 OK filter_switch", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
