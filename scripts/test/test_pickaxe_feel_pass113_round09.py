"""Pickaxe feel pass 113 round 09: doc says fixed list is empty and no parse fix was made (TEST ONLY)."""
from __future__ import annotations
import hashlib, importlib.util, json, re, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/PARSE-AUDIT.md"
SCRIPT = ROOT / "scripts/test/luau_parse_audit.py"
LOG = ROOT / "captures/pickaxe-feel-pass113/luau-parse-audit.log"
BETA = ROOT / "projects/hidden-gems-beta"
MAP = ROOT / "projects/hidden-gems"
def txt(p: Path) -> str:
    return p.read_text(encoding="utf-8")
def pre(t):
    t.assertTrue(DOC.exists(), "docs/PARSE-AUDIT.md missing")
    t.assertTrue(SCRIPT.exists(), "scripts/test/luau_parse_audit.py missing")
    t.assertTrue(LOG.exists(), "captures/pickaxe-feel-pass113/luau-parse-audit.log missing")
def load_script():
    spec = importlib.util.spec_from_file_location("luau_parse_audit", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
class PickaxeFeelPass113Round09Test(unittest.TestCase):
    def test_round_09_fixed_empty(self):
        pre(self)
        d = txt(DOC)
        sec = d[d.index("## Faults fixed in this pass (0)"):d.index("## Faults left for the owner (5)")]
        self.assertIn("No fault was fixed in this pass", sec)
        self.assertIn("no before or after", sec)
        self.assertIn("No player source or behaviour changed", d)
        self.assertIn("Do not change behaviour", d)
        self.assertIn("make the file load", d)
        self.assertIn("keep the logic the same", d)
        self.assertIn("No parse fix was needed", d)
if __name__ == "__main__":
    unittest.main()
