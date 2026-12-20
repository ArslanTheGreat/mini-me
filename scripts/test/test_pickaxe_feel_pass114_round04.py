"""Pickaxe feel pass 114 round 04: case mismatch class is clean with zero faults (TEST ONLY)."""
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

class PickaxeFeelPass114Round04Test(unittest.TestCase):
    def test_round_04_case(self):
        pre(self)
        log = txt(LOG)
        self.assertIn("case=0", log)
        self.assertNotIn("FAULT case-mismatch", log)
        mod = load_script()
        with tempfile.TemporaryDirectory(dir=ROOT / "captures/pickaxe-feel-pass114") as td:
            base = Path(td)
            (base / "Foo.luau").write_text("return {}\n", encoding="utf-8")
            (base / "Caller.luau").write_text('local x = require("./foo")\n', encoding="utf-8")
            exact, mismatch = mod.relative_target(base / "Caller.luau", "./foo")
            self.assertIsNone(exact)
            self.assertEqual(mismatch.name, "Foo.luau")

if __name__ == "__main__":
    unittest.main()
