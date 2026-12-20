"""Pickaxe feel pass 114 round 16: fault module set is exactly six files (TEST ONLY)."""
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

class PickaxeFeelPass114Round16Test(unittest.TestCase):
    def test_round_16_fault_files(self):
        pre(self)
        lines = txt(LOG).splitlines()
        fault = sorted(l[len("MODULE FAULT "):] for l in lines if l.startswith("MODULE FAULT "))
        self.assertEqual(fault, sorted([
            "projects/hidden-gems/Client/BetaClientLink.luau",
            "projects/hidden-gems/Server/Boot.luau",
            "projects/hidden-gems/Server/Top/GemkinMine.luau",
            "projects/hidden-gems/Shared/GemkinPools.luau",
            "projects/hidden-gems/Shared/Mining.luau",
            "projects/hidden-gems/src/shared/Mining.luau",
        ]))
        self.assertFalse(any("projects/hidden-gems-beta/" in f for f in fault))

if __name__ == "__main__":
    unittest.main()
