"""Pickaxe feel pass 115 round 18: doc keeps docs-only scope and guards (TEST ONLY)."""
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

class PickaxeFeelPass115Round18Test(unittest.TestCase):
    def test_round_18_scope(self):
        pre(self)
        doc = txt(DOC)
        self.assertIn("TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish", doc)
        self.assertIn("no player source", doc)
        self.assertIn("Pass 115", doc)
        hashes = __import__("json").loads(txt(ROOT / "docs/HUD-READONLY-HASHES.json"))
        def walk(obj):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    if isinstance(v, str) and len(v) == 64 and (ROOT / k).exists():
                        self.assertEqual(hashlib.sha256((ROOT / k).read_bytes()).hexdigest(), v, k)
                    else:
                        walk(v)
            elif isinstance(obj, list):
                for v in obj:
                    walk(v)
        walk(hashes)

if __name__ == "__main__":
    unittest.main()
