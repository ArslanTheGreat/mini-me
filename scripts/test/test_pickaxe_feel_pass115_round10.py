"""Pickaxe feel pass 115 round 10: LIVE-PARTY has real file line and keep hook recommendation (TEST ONLY)."""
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
    t.assertIn("Total decisions: **33**", txt(DOC))

class PickaxeFeelPass115Round10Test(unittest.TestCase):
    def test_round_10_live_party(self):
        pre(self)
        p = sec("LIVE-PARTY")
        self.assertIn("projects/hidden-gems/Server/Boot.luau:122", p)
        self.assertIn("script.Parent.Party", p)
        self.assertIn("live-only", p.lower())
        self.assertIn("docs/GEMKINS.md", p)
        self.assertIn("Needs your call", p)
        rec = [l for l in p.splitlines() if "**Recommendation:**" in l]
        self.assertEqual(len(rec), 1)
        self.assertIn("keep the guarded hook", rec[0].lower())

if __name__ == "__main__":
    unittest.main()
