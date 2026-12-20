"""Pickaxe feel pass 115 round 07: PARSE-MOVE lists all five movement files and lines (TEST ONLY)."""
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

class PickaxeFeelPass115Round07Test(unittest.TestCase):
    def test_round_07_parse_files(self):
        pre(self)
        p = sec("PARSE-MOVE")
        for needle in (
            "projects/hidden-gems-beta/src/client/FootIK.luau:226",
            "projects/hidden-gems-beta/src/client/Locomotion.luau:50",
            "projects/hidden-gems-beta/src/client/PlayerMoves.luau:611",
            "projects/hidden-gems/Client/FootIK.luau:226",
            "projects/hidden-gems/Client/Locomotion.luau:50",
        ):
            self.assertIn(needle, p)
        self.assertIn("map playermoves.luau is clean", p.lower())

if __name__ == "__main__":
    unittest.main()
