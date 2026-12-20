"""Pickaxe feel pass 115 round 15: existing 16 rows keep order and wording (TEST ONLY)."""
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
    t.assertIn("Total decisions: **21**", txt(DOC))

class PickaxeFeelPass115Round15Test(unittest.TestCase):
    def test_round_15_old_rows(self):
        pre(self)
        doc = txt(DOC)
        old = doc[doc.index("## 1. CURVE"):doc.index("## 17. PARSE-MOVE")]
        for n in range(1, 17):
            self.assertRegex(old, rf"(?m)^## {n}\. ")
        self.assertIn("## 1. CURVE - Pickaxe tier curve (Taste, block now)", old)
        self.assertIn("## 16. SHAPE - Eight tier pickaxe meshes share one silhouette (Taste, can wait)", old)
        self.assertEqual([l for l in old.splitlines() if l.startswith("## ")][:1], ["## 1. CURVE - Pickaxe tier curve (Taste, block now)"])

if __name__ == "__main__":
    unittest.main()
