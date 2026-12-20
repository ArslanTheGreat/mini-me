"""Pass 113 generator: 20 fail-first Luau parse audit checks (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 113 round {n:02d}: {title} (TEST ONLY)."""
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
class PickaxeFeelPass113Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        pre(self)
{body}
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("audit script exists, compiles and exposes the audit and skip helpers", "script", '''        run = subprocess.run([sys.executable, str(SCRIPT), "--help"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("--log", run.stdout)
        mod = load_script()
        for name in ("find_parser", "skip_class", "audit", "luau_files"):
            self.assertTrue(hasattr(mod, name), name)'''),
("parse audit doc exists with title and TEST ONLY scope", "doc", '''        d = txt(DOC)
        self.assertIn("# Pickaxe Feel Parse Audit - Pass 113", d)
        self.assertIn("TEST ONLY", d)'''),
("capture log records 553 files, 548 clean, 5 failing and 0 skipped", "summary", '''        log = txt(LOG)
        self.assertIn("SUMMARY total=553 checked=553 clean=548 failing=5 skipped=0 parser=luau-analyze", log)
        self.assertEqual(sum(1 for line in log.splitlines() if line.startswith("CLEAN ")), 548)
        self.assertEqual(sum(1 for line in log.splitlines() if line.startswith("FAIL ")), 5)
        self.assertEqual(sum(1 for line in log.splitlines() if line.startswith("SKIP:")), 0)'''),
("audit walks every .luau file in beta and map projects exactly once", "coverage", '''        files = sorted(str(p.relative_to(ROOT)) for p in list(BETA.rglob("*.luau")) + list(MAP.rglob("*.luau")))
        self.assertEqual(len(files), 553)
        listed = []
        for line in txt(LOG).splitlines():
            m = re.match(r"^(?:CLEAN|FAIL|SKIP:[a-z-]+) (\\S+)", line)
            if m:
                listed.append(m.group(1).split(":")[0] if line.startswith("FAIL ") else m.group(1))
        fail_paths = [l[5:].split(":")[0] for l in txt(LOG).splitlines() if l.startswith("FAIL ")]
        clean_paths = [l[6:] for l in txt(LOG).splitlines() if l.startswith("CLEAN ")]
        got = sorted(clean_paths + fail_paths)
        self.assertEqual(got, files)
        self.assertEqual(len(set(got)), 553)'''),
("log names the five movement parse faults with line and reason", "faults", '''        log = txt(LOG)
        expected = [
            "FAIL projects/hidden-gems-beta/src/client/FootIK.luau:226:1 SyntaxError: Expected <eof>, got 'end'",
            "FAIL projects/hidden-gems-beta/src/client/Locomotion.luau:50:97 SyntaxError: Expected 'then' when parsing if then else expression, got ')'",
            "FAIL projects/hidden-gems-beta/src/client/PlayerMoves.luau:611:1 SyntaxError: Expected <eof>, got 'end'",
            "FAIL projects/hidden-gems/Client/FootIK.luau:226:1 SyntaxError: Expected <eof>, got 'end'",
            "FAIL projects/hidden-gems/Client/Locomotion.luau:50:97 SyntaxError: Expected 'then' when parsing if then else expression, got ')'",
        ]
        for line in expected:
            self.assertIn(line, log)
        self.assertNotIn("FAIL projects/hidden-gems/Client/PlayerMoves.luau", log)'''),
("doc has three lists: clean files with count, fixed faults and faults left", "three_lists", '''        d = txt(DOC)
        self.assertIn("## Clean files (548)", d)
        self.assertIn("## Faults fixed in this pass (0)", d)
        self.assertIn("## Faults left for the owner (5)", d)
        self.assertIn("231 clean files in `projects/hidden-gems-beta`", d)
        self.assertIn("317 clean files in `projects/hidden-gems`", d)
        self.assertIn("548 clean files in all", d)'''),
("doc says all five faults are movement files and need a movement decision", "movement", '''        d = txt(DOC)
        self.assertIn("All 5 faults are in movement files", d)
        self.assertIn("need a movement decision", d)
        self.assertIn("FootIK.luau", d)
        self.assertIn("Locomotion.luau", d)
        self.assertIn("PlayerMoves.luau", d)
        self.assertIn("not edited", d)'''),
("doc lists every left fault with file, line, wrong text and owner action", "left_list", '''        d = txt(DOC)
        for needle in ("projects/hidden-gems-beta/src/client/FootIK.luau", "line 226", "Expected <eof>, got 'end'", "projects/hidden-gems-beta/src/client/Locomotion.luau", "line 50", "Expected 'then' when parsing if then else expression, got ')'", "projects/hidden-gems-beta/src/client/PlayerMoves.luau", "line 611", "projects/hidden-gems/Client/FootIK.luau", "projects/hidden-gems/Client/Locomotion.luau"):
            self.assertIn(needle, d)'''),
("doc says fixed list is empty and no parse fix was made", "fixed_empty", '''        d = txt(DOC)
        sec = d[d.index("## Faults fixed in this pass (0)"):d.index("## Faults left for the owner (5)")]
        self.assertIn("No fault was fixed in this pass", sec)
        self.assertIn("no before or after", sec)
        self.assertIn("No player source or behaviour changed", d)
        self.assertIn("Do not change behaviour", d)
        self.assertIn("make the file load", d)
        self.assertIn("keep the logic the same", d)
        self.assertIn("No parse fix was needed", d)'''),
("audit script skips data-table and Studio-only false-alarm classes", "skip", '''        mod = load_script()
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "sample.data.luau"
            data.write_text("--!data-table\\n{ a = 1 }\\n", encoding="utf-8")
            studio = Path(tmp) / "probe.studio.luau"
            studio.write_text("--!studio-only\\nprint('studio')\\n", encoding="utf-8")
            normal = Path(tmp) / "normal.luau"
            normal.write_text("local x = 1\\nreturn x\\n", encoding="utf-8")
            self.assertEqual(mod.skip_class(data), "data-table")
            self.assertEqual(mod.skip_class(studio), "studio-only")
            self.assertIsNone(mod.skip_class(normal))'''),
("doc says no current false alarm and explains the skip classes", "false_alarm", '''        d = txt(DOC)
        self.assertIn("## False alarms", d)
        self.assertIn("no false alarm", d.lower())
        self.assertIn("data table", d.lower())
        self.assertIn("Studio-only", d)
        self.assertIn("skipped=0", d)
        self.assertIn("--!data-table", d)
        self.assertIn("--!studio-only", d)'''),
("movement files keep their exact bytes and parse-fault lines", "movement_guards", '''        hashes = {
            "projects/hidden-gems-beta/src/client/FootIK.luau": "0c682682f794cf5b",
            "projects/hidden-gems-beta/src/client/Locomotion.luau": "b9f6abc98334db40",
            "projects/hidden-gems-beta/src/client/PlayerMoves.luau": "dbf69d35df3a7d89",
            "projects/hidden-gems/Client/FootIK.luau": "0c682682f794cf5b",
            "projects/hidden-gems/Client/Locomotion.luau": "b9f6abc98334db40",
            "projects/hidden-gems/Client/PlayerMoves.luau": "517f61db34b368c5",
        }
        for rel, digest in hashes.items():
            self.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:16], digest, rel)
        f = txt(BETA / "src/client/FootIK.luau").splitlines()
        self.assertEqual(f[225].strip(), "end")
        l = txt(BETA / "src/client/Locomotion.luau").splitlines()
        self.assertIn("if humanoid.UseJumpPower and humanoid.JumpPower or humanoid.JumpHeight", l[49])
        pm = txt(BETA / "src/client/PlayerMoves.luau").splitlines()
        self.assertEqual(pm[610].strip(), "end")'''),
("protected files stay byte-identical and no pass 113 marker enters source", "protected_guards", '''        self.assertEqual(hashlib.sha256((BETA / "src/shared/Pickaxe.luau").read_bytes()).hexdigest()[:16], "153f021c0278137f")
        self.assertEqual(hashlib.sha256((BETA / "src/shared/Tools.luau").read_bytes()).hexdigest()[:16], "9fd4a447163c380d")
        self.assertEqual(hashlib.sha256((BETA / "src/shared/PickaxeJuice.luau").read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256((BETA / "src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256((BETA / "src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        hud = json.loads(txt(ROOT / "docs/HUD-READONLY-HASHES.json"))["files"]
        for rel, digest in hud.items():
            self.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest(), digest, rel)
        hits = [str(p.relative_to(ROOT)) for base in (BETA, MAP) for p in base.rglob("*.luau") if "PASS_113" in txt(p) or "pass113" in txt(p)]
        self.assertEqual(hits, [])'''),
("audit script reports clean or failing with line and reason per file", "reporting", '''        mod = load_script()
        self.assertTrue(callable(mod.find_parser))
        self.assertTrue(callable(mod.audit))
        text = txt(SCRIPT)
        self.assertIn("clean ", text.lower())
        self.assertIn("SyntaxError", text)
        self.assertIn("SUMMARY total=", text)
        self.assertIn("args.log", text)
        log = txt(LOG)
        self.assertTrue(log.splitlines()[0].startswith("#"))
        for line in log.splitlines():
            if line.startswith("CLEAN "):
                self.assertTrue(line.endswith(".luau"))
            elif line.startswith("FAIL "):
                self.assertRegex(line, r"^FAIL \\S+\\.luau:\\d+:\\d+ SyntaxError: .+$")'''),
("audit script defaults its log to the pass 113 capture path", "default_log", '''        text = txt(SCRIPT)
        self.assertIn("captures/pickaxe-feel-pass113/luau-parse-audit.log", text)
        self.assertIn("projects/hidden-gems-beta", text)
        self.assertIn("projects/hidden-gems", text)
        self.assertIn("exit 1", text.lower())'''),
("doc names the audit tool, parser and capture log path", "target1", '''        d = txt(DOC)
        for needle in ("scripts/test/luau_parse_audit.py", "luau-analyze", "captures/pickaxe-feel-pass113/luau-parse-audit.log", "553"):
            self.assertIn(needle, d)'''),
("doc says these faults block the files from loading in Studio", "dead_script", '''        d = txt(DOC)
        self.assertIn("A script that does not parse is a dead script in Studio", d)
        self.assertIn("will not load", d)
        self.assertIn("Expected <eof>, got 'end'", d)
        self.assertIn("if then else expression", d)'''),
("doc states TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish", "test_only", '''        d = txt(DOC)
        for needle in ("TEST ONLY", "0 Studio Play frames", "no Studio writes", "no save", "no publish"):
            self.assertIn(needle, d)
        self.assertIn("Boofy's HUD files untouched", d)
        self.assertIn("mine files untouched", d)
        self.assertIn("card art", d)
        self.assertIn("Gemkin data", d)
        self.assertIn("ladder", d)'''),
("ledger has 20 pickaxe feel pass 113 TEST ONLY rows", "ledger", '''        ledger = txt(ROOT / "docs/PROOF-LEDGER.md")
        rows = [l for l in ledger.splitlines() if l.startswith("| pickaxe feel pass 113 |")]
        self.assertEqual(len(rows), 20)
        self.assertTrue(all("| TEST ONLY |" in l for l in rows))
        self.assertTrue(all("| 113 |" not in l for l in rows))
        self.assertEqual(sum(1 for l in rows if l.startswith("| pickaxe feel pass 113 |")), 20)'''),
("close-out has queue entry, Central BUCK heading and count mirror matching README", "closeout", '''        d = txt(DOC)
        queue = txt(ROOT / "plans/QUEUE-REPO.md")
        self.assertIn("## Pickaxe feel pass 113", queue)
        self.assertIn("PARSE-AUDIT.md", queue)
        first = txt(ROOT / "BOARD-BUFFY.md")
        top = first[first.index("### ["):]
        self.assertIn("from: buck", top.splitlines()[0].lower())
        self.assertIn("CST", top.splitlines()[0])
        self.assertIn("PARSE-AUDIT.md", top.split("\\n\\n")[1])
        readme = txt(ROOT / "README.md")
        m = re.search(r"# (\\d+) tests, stdlib only", readme)
        self.assertTrue(m)
        count = m.group(1)
        self.assertIn(f"Count mirror is {count}", d)
        self.assertIn("proof_ledger.py --check", d)
        self.assertIn("queue_check", d)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass113_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
