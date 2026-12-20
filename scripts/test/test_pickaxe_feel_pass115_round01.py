"""Pickaxe feel pass 115 round 01: summary shows 21 decisions and keeps old 16 sections (TEST ONLY)."""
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

class PickaxeFeelPass115Round01Test(unittest.TestCase):
    def test_round_01_total(self):
        pre(self)
        self.assertEqual(len(sections()), 28)
        doc = txt(DOC)
        for n, label in ((1,"CURVE"),(2,"GRIP"),(16,"SHAPE"),(17,"TEXT-CASE"),(18,"TEXT-ROLE"),(23,"TEXT-HERIT"),(24,"PARSE-MOVE"),(25,"MOVE-LAYER"),(26,"LIVE-PARTY"),(27,"GEMKIN-MAP"),(28,"MINING-DUP")):
            self.assertRegex(doc, rf"(?m)^## {n}\. {label} - ")

if __name__ == "__main__":
    unittest.main()
