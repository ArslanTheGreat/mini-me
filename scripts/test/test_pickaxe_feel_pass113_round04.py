"""Pickaxe feel pass 113 round 04: audit walks every .luau file in beta and map projects exactly once (TEST ONLY)."""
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
class PickaxeFeelPass113Round04Test(unittest.TestCase):
    def test_round_04_coverage(self):
        pre(self)
        files = sorted(str(p.relative_to(ROOT)) for p in list(BETA.rglob("*.luau")) + list(MAP.rglob("*.luau")))
        self.assertEqual(len(files), 553)
        listed = []
        for line in txt(LOG).splitlines():
            m = re.match(r"^(?:CLEAN|FAIL|SKIP:[a-z-]+) (\S+)", line)
            if m:
                listed.append(m.group(1).split(":")[0] if line.startswith("FAIL ") else m.group(1))
        fail_paths = [l[5:].split(":")[0] for l in txt(LOG).splitlines() if l.startswith("FAIL ")]
        clean_paths = [l[6:] for l in txt(LOG).splitlines() if l.startswith("CLEAN ")]
        got = sorted(clean_paths + fail_paths)
        self.assertEqual(got, files)
        self.assertEqual(len(set(got)), 553)
if __name__ == "__main__":
    unittest.main()
