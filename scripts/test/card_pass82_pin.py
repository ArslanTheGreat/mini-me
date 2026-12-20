"""Shared reads and 20 round checks for Card Audit Pass 82 (card lane 7 failing rows + box check)."""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from card_pass45_pin import ROOT, ART, MAP_ART, ROSTER  # noqa: E402
from card_pass73_pin import LANE_PAIRS  # noqa: E402

DOC = ROOT / "docs" / "CARD-AUDIT-PASS82.md"
CAP = ROOT / "captures" / "card-audit-pass82"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BUCK = ROOT / "docs" / "BUCK-HANDOFF.md"
CURRENT = ROOT / "docs" / "CURRENT-STATE.md"
PROGRESS = ROOT / "projects" / "hidden-gems" / "progress.json"
README = ROOT / "README.md"
CONTRACT = ROOT / "docs" / "CARD-ART-CONTRACT.md"
HUD_MANIFEST = ROOT / "docs" / "HUD-READONLY-HASHES.json"
HUD_TEST = HERE / "test_hud_icons.py"
PLAY_TEST = HERE / "test_play_fault_fixes.py"
WALK_TEST = HERE / "test_walkaround_run4.py"
BOX = HERE / "card_box_check.py"
BOX_TEST = HERE / "test_card_box_check.py"
STATUS = HERE / "card_lane_status.py"
CARD_ART_BETA = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
CARD_ART_MAP = ROOT / "projects" / "hidden-gems" / "assets" / "card-art"

PROTECTED_HASHES = {
    "projects/hidden-gems-beta/src/shared/Pickaxe.luau": "153f021c0278137f",
    "projects/hidden-gems/Shared/Pickaxe.luau": "153f021c0278137f",
    "projects/hidden-gems-beta/src/shared/Tools.luau": "9fd4a447163c380d",
    "projects/hidden-gems/Shared/Tools.luau": "9fd4a447163c380d",
    "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau": "3a55f902fdc2262a",
    "projects/hidden-gems/Shared/PickaxeJuice.luau": "3a55f902fdc2262a",
    "docs/CARD-ART-CONTRACT.md": "3fce38dbfc778223",
}

ROW_NAMES = [
    "test_card_pass77_round20.T.test_closeout",
    "test_card_pass78_round20.T.test_closeout",
    "test_card_pass80_round20.T.test_round20",
    "test_hud_icons.HudCurrencyIcons.test_one_glyph_chip_per_currency",
    "test_play_fault_fixes.PlayFaultFixes.test_mica_lead_card_clears_the_spawn_board",
    "test_walkaround_run4.CompanionCardClearsBoardAndPortal.test_lead_card_is_big_and_clears_by_offset",
]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def luau_dir() -> str:
    for p in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau",
              Path("/tmp/luau-pass77/luau"), Path(shutil.which("luau") or "/nonexistent")):
        if p.is_file():
            return str(p.parent)
    return ""


def env_with_luau() -> dict:
    env = dict(os.environ)
    d = luau_dir()
    if d:
        env["PATH"] = d + os.pathsep + env.get("PATH", "")
    return env


def run_named(names: list[str] | None = None) -> tuple[bool, int, str]:
    names = names or ROW_NAMES
    code = (
        "import sys, unittest; sys.path.insert(0, 'scripts/test');"
        f"names={names!r};"
        "suite=unittest.defaultTestLoader.loadTestsFromNames(names);"
        "res=unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite);"
        "print('PASS82_RESULT', len(res.failures), len(res.errors), res.testsRun);"
        "raise SystemExit(0 if res.wasSuccessful() else 1)"
    )
    proc = subprocess.run([sys.executable, "-c", code], cwd=str(ROOT), env=env_with_luau(),
                          text=True, capture_output=True, timeout=180)
    return proc.returncode == 0, proc.returncode, proc.stdout + proc.stderr


def box_check():
    import importlib
    if "card_box_check" in sys.modules:
        mod = sys.modules["card_box_check"]
    else:
        mod = importlib.import_module("card_box_check")
    return mod.check()


def run_proc(args: list[str], timeout: int = 180):
    return subprocess.run([sys.executable] + args, cwd=str(ROOT), env=env_with_luau(),
                          text=True, capture_output=True, timeout=timeout)


def round01(t) -> None:
    t.assertTrue(DOC.is_file(), "docs/CARD-AUDIT-PASS82.md must exist")
    log = CAP / "before-seven.log"
    t.assertTrue(log.is_file(), "captures/card-audit-pass82/before-seven.log must exist")
    text = read(log)
    for token in ("test_hud_icons.py", "line 31", "test_play_fault_fixes.py", "line 211",
                  "test_walkaround_run4.py", "line 34", "ROWS 6"):
        t.assertIn(token, text)


def round02(t) -> None:
    t.assertTrue(DOC.is_file(), "Pass 82 report missing")
    doc = read(DOC)
    for token in ("Target 1", "Target 2", "Target 3", "Target 4", "TEST ONLY", "0 Studio Play frames",
                  "test_card_pass77_round20", "test_card_pass78_round20", "test_card_pass80_round20",
                  "test_hud_icons.py", "test_play_fault_fixes.py", "test_walkaround_run4.py",
                  "stale test", "Glimmer", "EXP"):
        t.assertIn(token, doc, token)


def round03(t) -> None:
    src = read(HUD_TEST)
    t.assertNotIn('("Glimmer", "✦")', src)
    t.assertIn('("EXP", "✦")', src)
    t.assertIn('{"EXP","✦"', read(ROOT / "projects/hidden-gems-beta/src/client/HudClient.luau"))


def round04(t) -> None:
    src = read(PLAY_TEST)
    t.assertIn(r"-?[0-9.]+", src)
    t.assertIn("assertAlmostEqual(z, 5.8", src)
    t.assertIn("4.8", src)


def round05(t) -> None:
    src = read(WALK_TEST)
    t.assertIn(r"-?[0-9.]+", src)
    t.assertIn("[1] = CFrame.new(4.8, -1.7, 5.8)", src)


def round06(t) -> None:
    ok, rc, out = run_named(["test_hud_icons.HudCurrencyIcons.test_one_glyph_chip_per_currency"])
    t.assertTrue(ok, out[-1200:])


def round07(t) -> None:
    ok, rc, out = run_named(["test_play_fault_fixes.PlayFaultFixes.test_mica_lead_card_clears_the_spawn_board"])
    t.assertTrue(ok, out[-1200:])


def round08(t) -> None:
    ok, rc, out = run_named(["test_walkaround_run4.CompanionCardClearsBoardAndPortal.test_lead_card_is_big_and_clears_by_offset"])
    t.assertTrue(ok, out[-1200:])


def round09(t) -> None:
    ok, rc, out = run_named()
    t.assertTrue(ok, out[-1200:])
    t.assertIn("PASS82_RESULT 0 0", out)


def round10(t) -> None:
    t.assertTrue(BOX.is_file(), "scripts/test/card_box_check.py must exist")
    r = box_check()
    t.assertTrue(r["ok"], r.get("bad", [])[:2])
    t.assertIn("CARD BOX CHECK: OK", __import__("card_box_check").line(r))


def round11(t) -> None:
    t.assertTrue(BOX.is_file())
    r = box_check()
    t.assertEqual(r["girls"], 43)
    t.assertEqual(r["checked"], 86)
    t.assertEqual(r["outside"], 0)
    t.assertTrue(r["marks_ok"])
    for g in r["results"]:
        for size, row in g["sizes"].items():
            t.assertTrue(row["crest_inside"] and row["letter_inside"] and row["name_inside"], (g["id"], size))


def round12(t) -> None:
    src = read(STATUS)
    t.assertIn("card_box_check", src)
    t.assertIn("CARD BOX CHECK", src)
    p = run_proc(["scripts/test/card_lane_status.py"])
    t.assertEqual(p.returncode, 0, p.stdout + p.stderr)
    t.assertIn("CARD BOX CHECK: OK", p.stdout)
    t.assertIn("CARD LANE STATUS: OK", p.stdout)


def round13(t) -> None:
    t.assertTrue(BOX.is_file())
    mod = __import__("card_box_check")
    fake = {"ok": False, "outside": 1, "marks_ok": True, "checked": 86, "bad": [{"id": "x"}]}
    t.assertIn("CARD BOX CHECK: FAIL", mod.line(fake))
    good = {"ok": True, "girls": 43, "outside": 0, "marks_ok": True, "checked": 86, "bad": []}
    t.assertIn("43/43", mod.line(good))


def round14(t) -> None:
    t.assertTrue(DOC.is_file())
    doc = read(DOC)
    low = doc.lower()
    for token in ("before", "after", "4", "0", "7", "132 x 200", "264 x 400", "43/43",
                  "CARD BOX CHECK: OK", "no shape outside"):
        t.assertIn(token.lower() if token.startswith("no shape") else token, low if token.startswith("no shape") else doc, token)
    t.assertIn("cards outside", low)


def round15(t) -> None:
    t.assertTrue(DOC.is_file(), "Pass 82 report missing")
    manifest = json.loads(read(HUD_MANIFEST))["files"]
    for rel, want in manifest.items():
        t.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest(), want, rel)
    for rel, want in PROTECTED_HASHES.items():
        t.assertEqual(sha(ROOT / rel), want, rel)
    t.assertEqual(read(ART), read(MAP_ART), "CardArt BETA/map byte-identical")
    t.assertEqual(len([p for p in CARD_ART_BETA.glob("*") if p.is_file()]), 1, "no new card art")
    t.assertEqual(len([p for p in CARD_ART_MAP.glob("*") if p.is_file()]) if CARD_ART_MAP.exists() else 0, 0, "no new card art")


def round16(t) -> None:
    for name in ("README.md", "before-seven.log", "fail-first.log", "focused.log", "card-suite.log",
                 "proof-ledger.log", "queue.log", "box-check.log", "merge-heading.log"):
        t.assertTrue((CAP / name).is_file(), f"captures/card-audit-pass82/{name} must exist")
    t.assertTrue(BOX_TEST.is_file(), "test_card_box_check.py must exist")


def round17(t) -> None:
    rows = [l for l in read(LEDGER).splitlines() if l.startswith("| card audit pass 82 |")]
    t.assertGreaterEqual(len(rows), 20, len(rows))
    for line in rows:
        t.assertIn("TEST ONLY", line)
    t.assertTrue(any("| 20 |" in line for line in rows))
    t.assertTrue(any(re.search(r"\| [0-9a-f]{7,} \| TEST ONLY \|$", line) for line in rows), "artifact hash reference")


def round18(t) -> None:
    for path in (QUEUE, BUCK, CURRENT, WHERE):
        t.assertIn("Pass 82", read(path), path.name)
    board = read(BOARD)
    first = board[board.index("### ["):]
    head = first.split("\n\n")[0] + "\n\n" + (first.split("\n\n")[1] if "\n\n" in first else "")
    t.assertIn("FROM: BUCK", head)
    t.assertIn("CST", head.splitlines()[0])
    t.assertIn("pass 82", first[:1800].lower())
    t.assertIn("OWNER-DECISIONS.md", first[:1600])


def round19(t) -> None:
    import test_count_mirror as mirror
    real, readme, feed = mirror.real_count(), mirror.readme_count(), mirror.feed_count()
    t.assertEqual(real, readme, "README count mirror must equal real suite")
    t.assertEqual(real, feed, "progress feed count mirror must equal real suite")
    prog = json.loads(read(PROGRESS))
    checks = "\n".join(str(x) for x in prog["checks"])
    t.assertIn("Pass 82", checks)
    t.assertIn("Python tests", checks)


def round20(t) -> None:
    t.assertTrue(DOC.is_file())
    p = run_proc(["scripts/proof_ledger.py", "--check"])
    t.assertEqual(p.returncode, 0, p.stdout + p.stderr)
    t.assertIn("TEST ONLY", p.stdout)
    q = run_proc(["scripts/queue_check.py"])
    t.assertEqual(q.returncode, 0, q.stdout + q.stderr)
    s = run_proc(["scripts/test/card_lane_status.py"])
    t.assertEqual(s.returncode, 0, s.stdout + s.stderr)
    t.assertIn("CARD LANE STATUS: OK", s.stdout)
    doc = read(DOC)
    for token in ("proof_ledger --check", "queue_check", "HEAD:main", "Pass 82"):
        t.assertIn(token, doc)


ROUNDS = [round01, round02, round03, round04, round05, round06, round07, round08, round09, round10,
          round11, round12, round13, round14, round15, round16, round17, round18, round19, round20]


def run_round(n: int, case) -> None:
    ROUNDS[n - 1](case)
