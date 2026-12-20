"""Pickaxe feel pass 115 round 05: fast path line covers all 21 labels (TEST ONLY)."""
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
    t.assertIn("Total decisions: **28**", txt(DOC))

class PickaxeFeelPass115Round05Test(unittest.TestCase):
    def test_round_05_fastpath(self):
        pre(self)
        s = summary()
        m = re.search(r"- `([^`]+)`\.", s)
        self.assertTrue(m, "fast path line missing")
        line = m.group(1)
        for token in ("CURVE B","GRIP fix","PRINTS quiet","BUILD once","MINE-HIT one","MINE-DRAG fix","MINE-RESET listener","SYNC yes","ART yes","SPACING wait","TOAST 14","GEMKIN clean","SAVE fix","TALK writer","AWARD keep","SHAPE A","PARSE-MOVE fix","MOVE-LAYER keep hook","LIVE-PARTY keep hook","GEMKIN-MAP keep probe","MINING-DUP separate"):
            self.assertIn(token, line)

if __name__ == "__main__":
    unittest.main()
