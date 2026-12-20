"""Pickaxe feel pass 114 round 09: docs states scope, movement untouched and TEST ONLY (TEST ONLY)."""
from __future__ import annotations
import hashlib, importlib.util, json, re, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/MODULE-AUDIT.md"
SCRIPT = ROOT / "scripts/test/luau_module_audit.py"
RUNNER = ROOT / "scripts/luau_audits.py"
LOG = ROOT / "captures/pickaxe-feel-pass114/module-audit.log"
COMBINED_LOG = ROOT / "captures/pickaxe-feel-pass114/luau-audits.log"
SUMMARY = "SUMMARY files=553 clean_modules=547 fault_modules=6 requires_checked=938 dynamic_skipped=21 external=2 faults=5 missing=4 case=0 duplicate=1 fixed=0 left=5 unused=225"

def txt(p: Path) -> str:
    return p.read_text(encoding="utf-8")

def pre(t):
    t.assertTrue(DOC.exists(), "docs/MODULE-AUDIT.md missing")
    t.assertTrue(SCRIPT.exists(), "scripts/test/luau_module_audit.py missing")
    t.assertTrue(RUNNER.exists(), "scripts/luau_audits.py missing")
    t.assertTrue(LOG.exists(), "captures/pickaxe-feel-pass114/module-audit.log missing")

def load_script():
    spec = importlib.util.spec_from_file_location("luau_module_audit", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

class PickaxeFeelPass114Round09Test(unittest.TestCase):
    def test_round_09_scope(self):
        pre(self)
        d = txt(DOC)
        self.assertIn("553", d)
        self.assertIn("TEST ONLY", d)
        self.assertIn("0 Studio Play frames", d)
        self.assertIn("no Studio writes", d)
        self.assertIn("no save", d)
        self.assertIn("no publish", d)
        self.assertIn("movement", d.lower())
        self.assertIn("parse audit", d.lower())
        hashes = json.loads(txt(ROOT / "docs/HUD-READONLY-HASHES.json"))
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
