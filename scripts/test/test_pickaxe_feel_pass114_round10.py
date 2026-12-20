"""Pickaxe feel pass 114 round 10: combined runner ends with one OK or FAIL line (TEST ONLY)."""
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

class PickaxeFeelPass114Round10Test(unittest.TestCase):
    def test_round_10_combined(self):
        pre(self)
        run = subprocess.run([sys.executable, str(RUNNER), "--help"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("--log", run.stdout)
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "combined.log"
            run = subprocess.run([sys.executable, str(RUNNER), "--log", str(log_path)], cwd=ROOT, capture_output=True, text=True, timeout=120)
            last = [l for l in run.stdout.splitlines() if l.strip()][-1]
            self.assertIn(last, ("LUAU AUDITS OK", "LUAU AUDITS FAIL"))
            self.assertEqual(last, "LUAU AUDITS FAIL")
            self.assertEqual(run.returncode, 1)
            self.assertEqual(txt(log_path).splitlines()[-1], "LUAU AUDITS FAIL")
            self.assertTrue(COMBINED_LOG.exists())

if __name__ == "__main__":
    unittest.main()
