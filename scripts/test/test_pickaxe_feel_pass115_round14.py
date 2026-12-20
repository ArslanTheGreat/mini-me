"""Pickaxe feel pass 115 round 14: doc states which one is plain fault and which need his call (TEST ONLY)."""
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

class PickaxeFeelPass115Round14Test(unittest.TestCase):
    def test_round_14_classification(self):
        pre(self)
        s = summary()
        self.assertIn("Plain fault fix with no taste (1 of 5): PARSE-MOVE", s)
        self.assertIn("Needs your call (5 of 5): MOVE-LAYER, LIVE-PARTY, GEMKIN-MAP, MINING-DUP, UNUSED-SET", s)
        self.assertIn("## 24. PARSE-MOVE - Five movement parse faults (Plain fault fix, block now)", txt(DOC))
        for label in ("MOVE-LAYER","LIVE-PARTY","GEMKIN-MAP","MINING-DUP"):
            self.assertIn("Needs your call", sec(label), label)

if __name__ == "__main__":
    unittest.main()
