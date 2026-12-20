"""Pickaxe feel pass 115 round 20: queue board and ledger carry pass 115 (TEST ONLY)."""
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

class PickaxeFeelPass115Round20Test(unittest.TestCase):
    def test_round_20_closeout_links(self):
        pre(self)
        queue = txt(QUEUE)
        self.assertIn("## Pickaxe feel pass 115", queue)
        self.assertIn("OWNER-DECISIONS.md", queue)
        top = txt(BOARD)
        first = top[top.index("### ["):]
        self.assertIn("from: buck", first.splitlines()[0].lower())
        self.assertIn("CST", first.splitlines()[0])
        self.assertIn("OWNER-DECISIONS.md", first.split("\n\n")[1])
        rows = [l for l in txt(LEDGER).splitlines() if "pickaxe feel pass 115" in l.lower()]
        self.assertGreaterEqual(len(rows), 20)
        self.assertTrue(all("TEST ONLY" in r for r in rows[:20]))
        self.assertIn("Point all five left faults onto docs/OWNER-DECISIONS.md as decisions 24 to 28.", txt(BUCK))

if __name__ == "__main__":
    unittest.main()
