"""Pickaxe feel pass 113 round 10: audit script skips data-table and Studio-only false-alarm classes (TEST ONLY)."""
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
class PickaxeFeelPass113Round10Test(unittest.TestCase):
    def test_round_10_skip(self):
        pre(self)
        mod = load_script()
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "sample.data.luau"
            data.write_text("--!data-table\n{ a = 1 }\n", encoding="utf-8")
            studio = Path(tmp) / "probe.studio.luau"
            studio.write_text("--!studio-only\nprint('studio')\n", encoding="utf-8")
            normal = Path(tmp) / "normal.luau"
            normal.write_text("local x = 1\nreturn x\n", encoding="utf-8")
            self.assertEqual(mod.skip_class(data), "data-table")
            self.assertEqual(mod.skip_class(studio), "studio-only")
            self.assertIsNone(mod.skip_class(normal))
if __name__ == "__main__":
    unittest.main()
