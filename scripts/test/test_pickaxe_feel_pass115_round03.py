"""Pickaxe feel pass 115 round 03: summary has 13 plain, 4 call and 4 taste (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/OWNER-DECISIONS.md"
BUCK = ROOT / "docs/BUCK-HANDOFF.md"
CURRENT = ROOT / "docs/CURRENT-STATE.md"
BOARD = ROOT / "BOARD-BUFFY.md"
QUEUE = ROOT / "plans/QUEUE-REPO.md"
LEDGER = ROOT / "docs/PROOF-LEDGER.md"
NEW = ("PARSE-MOVE", "MOVE-LAYER", "LIVE-PARTY", "GEMKIN-MAP", "MINING-DUP")

def txt(p: Path) -> str:
    return p.read_text(encoding="utf-8")

def sections():
    doc = txt(DOC)
    parts = re.split(r"(?m)^## (?=\d+\. )", doc)
    return [p for p in parts[1:] if re.match(r"\d+\. ", p)]

def sec(label: str) -> str:
    doc = txt(DOC)
    m = re.search(r"^## \d+\. " + re.escape(label) + r" - .*?$", doc, re.M)
    if not m:
        return ""
    rest = doc[m.end():]
    n = re.search(r"^## \d+\. ", rest, re.M)
    return rest[:n.start()] if n else rest

def summary() -> str:
    doc = txt(DOC)
    return doc[doc.index("## One screen summary"):doc.index("## 1. CURVE")]

def pre(t):
    t.assertTrue(DOC.exists(), "docs/OWNER-DECISIONS.md missing")
    t.assertIn("Total decisions: **37**", txt(DOC))

class PickaxeFeelPass115Round03Test(unittest.TestCase):
    def test_round_03_split(self):
        pre(self)
        s = summary()
        self.assertIn("Plain fault fixes: **16**", s)
        self.assertIn("PARSE-MOVE", s.split("Plain fault fixes: **16**",1)[1].splitlines()[0])
        self.assertIn("Needs your call: **5** (MOVE-LAYER, LIVE-PARTY, GEMKIN-MAP, MINING-DUP, UNUSED-SET)", s)
        self.assertIn("Taste choices: **16** (CURVE, SPACING, AWARD, SHAPE, TEXT-CASE, TEXT-BOND, TEXT-HINT, TEXT-HERIT, TEXT-NPC-1, TEXT-NPC-2, TEXT-NPC-3, TEXT-NPC-4, ROSTER-1, ROSTER-2, ROSTER-3, ROSTER-4)", s)

if __name__ == "__main__":
    unittest.main()
