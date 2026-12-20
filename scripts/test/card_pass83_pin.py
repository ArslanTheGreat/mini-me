"""Shared reads and 20 round checks for Card Audit Pass 83 (card roster data audit)."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from card_pass45_pin import ROOT, ART, MAP_ART, ROSTER  # noqa: E402
from card_pass73_pin import LANE_PAIRS  # noqa: E402

DOC = ROOT / "docs" / "CARD-ROSTER-AUDIT.md"
CAP = ROOT / "captures" / "card-audit-pass83"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BUCK = ROOT / "docs" / "BUCK-HANDOFF.md"
CURRENT = ROOT / "docs" / "CURRENT-STATE.md"
PROGRESS = ROOT / "projects" / "hidden-gems" / "progress.json"
README = ROOT / "README.md"
OWNER = ROOT / "docs" / "OWNER-DECISIONS.md"
CONTRACT = ROOT / "docs" / "CARD-ART-CONTRACT.md"
HUD_MANIFEST = ROOT / "docs" / "HUD-READONLY-HASHES.json"
CHECKER = HERE / "card_roster_check.py"
CHECK_TEST = HERE / "test_card_roster_check.py"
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

EXPECTED_RANKS = {"Prism": "S", "Radiant": "A", "Lustrous": "B", "Polished": "C", "Rough": "D"}
EXPECTED_RARITY = {"Prism": 2, "Radiant": 4, "Lustrous": 7, "Polished": 12, "Rough": 18}
EXPECTED_FAMILY = {"Ember": 8, "Tide": 8, "Verdant": 8, "Gale": 7, "Umbra": 5, "Radiant": 7}
EXPECTED_DECISIONS = {
    "pippa": ("Brave Stand", "Spark Chorus", "ROSTER-1"),
    "anwe": ("Bark Skin", "Bark Wrap", "ROSTER-2"),
    "lyn": ("Low Guard", "Low Cradle", "ROSTER-3"),
    "letty": ("Hearth Guard", "Hearth Bloom", "ROSTER-4"),
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def checker():
    import importlib
    if "card_roster_check" in sys.modules:
        return sys.modules["card_roster_check"]
    return importlib.import_module("card_roster_check")


def run_proc(args: list[str], timeout: int = 180):
    return subprocess.run([sys.executable] + args, cwd=str(ROOT), text=True,
                          capture_output=True, timeout=timeout)


def pre(t) -> None:
    t.assertTrue(CHECKER.is_file(), "scripts/test/card_roster_check.py must exist")
    t.assertTrue(DOC.is_file(), "docs/CARD-ROSTER-AUDIT.md must exist")
    t.assertTrue((CAP / "before.log").is_file(), "captures/card-audit-pass83/before.log must exist")


def table_rows(doc: str) -> list[list[str]]:
    rows = []
    for line in doc.splitlines():
        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 10 and re.fullmatch(r"\d+", cells[0]):
                rows.append(cells)
    return rows


def round01(t) -> None:
    pre(t)
    doc = read(DOC)
    rows = table_rows(doc)
    t.assertEqual(len(rows), 43, "one table with all 43 girls")
    t.assertTrue(CHECKER.is_file())
    t.assertTrue(CHECK_TEST.is_file())
    t.assertIn("43", read(CAP / "before.log"))


def round02(t) -> None:
    pre(t)
    r = checker().check()
    t.assertTrue(r["ok"], r["errors"])
    t.assertEqual(r["total"], 43)
    t.assertEqual(r["rarity_counts"], EXPECTED_RARITY)
    t.assertEqual(r["family_counts"], EXPECTED_FAMILY)
    t.assertEqual(r["starter"], "mica")
    t.assertEqual(r["meet_radius"], 14)
    t.assertEqual(r["rank_letters"], EXPECTED_RANKS)


def round03(t) -> None:
    pre(t)
    r = checker().check()
    t.assertEqual(len(r["girls"]), 43)
    for g in r["girls"]:
        t.assertTrue(g["ability_ok"], g)
        t.assertTrue(g["name_ok"], g)
        t.assertTrue(g["price_ok"], g)
        t.assertTrue(g["family_ok"], g)
        t.assertTrue(g["rank_ok"], g)
        t.assertTrue(g["ok"], g)
    t.assertEqual(sorted(r["decisions"]), sorted(EXPECTED_DECISIONS))


def round04(t) -> None:
    pre(t)
    C = checker()
    rows = C.parse_roster()
    bad = rows[:-1]
    r = C.check(bad)
    t.assertFalse(r["ok"])
    t.assertTrue(any("total girls 42" in e for e in r["errors"]), r["errors"])
    bad = [dict(x) for x in rows]
    bad[0]["ability"] = "Bogus Ability: nope."
    r = C.check(bad)
    t.assertFalse(r["ok"])
    t.assertTrue(any("does not resolve" in e for e in r["errors"]), r["errors"])
    for p in (0, -1, 50.5, "50", True, None):
        r = C.check(price=p)
        t.assertFalse(r["ok"], p)
        t.assertFalse(r["price_ok"], p)
    bad = [dict(x) for x in rows]
    bad[0]["name"] = "X" * 19
    t.assertFalse(C.check(bad)["ok"])
    bad = [dict(x) for x in rows]
    bad[0]["name"] = bad[1]["name"].upper()
    r = C.check(bad)
    t.assertFalse(r["ok"])
    t.assertTrue(any("duplicate names" in e for e in r["errors"]), r["errors"])
    bad = [dict(x) for x in rows]
    bad[0]["family"] = "Void"
    r = C.check(bad)
    t.assertFalse(r["ok"])
    t.assertTrue(any("no colour in the palette" in e for e in r["errors"]), r["errors"])


def round05(t) -> None:
    pre(t)
    p = run_proc(["scripts/test/card_roster_check.py"])
    t.assertEqual(p.returncode, 0, p.stdout + p.stderr)
    text = p.stdout.strip()
    t.assertEqual(len(text.splitlines()), 1, text)
    t.assertTrue(text.startswith("ROSTER CHECK: OK 43/43 girls"), text)
    for token in ("ranks 2/4/7/12/18", "families 8/8/8/7/5/7", "starter mica", "MEET_RADIUS 14",
                  "S/A/B/C/D", "43 abilities reachable", "prices 50 positive whole",
                  "43 names 1-18 unique", "43 family colours in palette"):
        t.assertIn(token, text)
    nd = run_proc(["scripts/test/card_roster_check.py", "--no-decisions"])
    t.assertNotEqual(nd.returncode, 0, "without ROSTER decision rows the four differences must fail")
    t.assertIn("ROSTER CHECK: FAIL", nd.stdout)


def round06(t) -> None:
    pre(t)
    C = checker()
    cfg = read(C.CONFIG)
    for name, want in (("wellPull", 50), ("wellPullBulk", 450), ("duplicateRefund", 25)):
        val = C.parse_scalar(cfg, name)
        t.assertEqual(val, want, name)
        t.assertIsInstance(val, int)
        t.assertGreater(val, 0)
    r = C.check()
    t.assertEqual(r["price"], 50)
    t.assertTrue(all(g["price"] == 50 and g["price_ok"] for g in r["girls"]))
    doc = read(DOC)
    t.assertIn("no per-girl price", doc.lower())
    t.assertIn("wellPull", doc)
    t.assertIn("50", doc)


def round07(t) -> None:
    pre(t)
    doc = read(DOC)
    rows = table_rows(doc)
    t.assertEqual(len(rows), 43)
    ids = [r[1].strip("` ") for r in rows]
    t.assertEqual(len(set(ids)), 43, ids)
    for row in rows:
        text = " | ".join(row)
        for token in ("PASS", "50", "S", "A", "B", "C", "D"):
            if token in ("S", "A", "B", "C", "D"):
                continue
            t.assertIn(token, text, row)
    for token in ("2 / 4 / 7 / 12 / 18", "Ember 8", "Tide 8", "Verdant 8", "Gale 7", "Umbra 5", "Radiant 7",
                  "mica", "MEET_RADIUS 14", "S Prism", "A Radiant", "B Lustrous", "C Polished", "D Rough"):
        t.assertIn(token, doc)


def round08(t) -> None:
    pre(t)
    owner = read(OWNER)
    t.assertIn("Total decisions: **37**", owner)
    t.assertIn("ROSTER-1", owner)
    for i, (gid, (card, live, label)) in enumerate(EXPECTED_DECISIONS.items(), start=34):
        t.assertIn(f"## {i}. {label} -", owner)
        t.assertIn(gid, owner)
        t.assertIn(card, owner)
        t.assertIn(live, owner)
        t.assertIn(f"[{label}](#{label})", owner)
    for label in ("ROSTER-1", "ROSTER-2", "ROSTER-3", "ROSTER-4"):
        start = owner.index(f"## ")
    for i, (gid, (card, live, label)) in enumerate(EXPECTED_DECISIONS.items(), start=34):
        start = owner.index(f"## {i}. {label} -")
        rest = owner[start:start + 1600]
        t.assertIn("**Recommendation:**", rest)
        t.assertIn("**Question:**", rest)


def round09(t) -> None:
    pre(t)
    for name in ("README.md", "before.log", "fail-first.log", "checker.log", "focused.log",
                 "card-suite.log", "proof-ledger.log", "queue.log", "merge-heading.log"):
        t.assertTrue((CAP / name).is_file(), f"captures/card-audit-pass83/{name} must exist")
    ff = read(CAP / "fail-first.log")
    t.assertIn("Ran 20 tests", ff)
    t.assertIn("FAILED (failures=20)", ff)
    foc = read(CAP / "focused.log")
    t.assertIn("Ran 20 tests", foc)
    t.assertIn("OK", foc)


def round10(t) -> None:
    pre(t)
    rows = [l for l in read(LEDGER).splitlines() if l.startswith("| card audit pass 83 |")]
    t.assertGreaterEqual(len(rows), 20, len(rows))
    for line in rows:
        t.assertIn("TEST ONLY", line)
        t.assertTrue(re.search(r"\| [0-9a-f]{7,} \| TEST ONLY \|$", line), line)
    t.assertTrue(any("| 20 |" in line for line in rows))


def round11(t) -> None:
    pre(t)
    for path in (QUEUE, BUCK, CURRENT, WHERE):
        t.assertIn("Pass 83", read(path), path.name)
    board = read(BOARD)
    first = board[board.index("### ["):]
    head = first.split("\n\n")[0] + "\n\n" + (first.split("\n\n")[1] if "\n\n" in first else "")
    t.assertIn("FROM: BUCK", head)
    t.assertIn("CST", head.splitlines()[0])
    low = first[:1800].lower()
    for token in ("pass 77", "pass 78", "pass 79", "pass 80", "pass 81", "pass 82", "pass 83",
                  "pass 115", "pass 116", "pass 70", "owner-decisions.md"):
        t.assertIn(token, low)
    t.assertIn("OWNER-DECISIONS.md", first[:1600])
    t.assertIn("**claim holds", head)
    t.assertIn("ROSTER-1", first[:1800])


def round12(t) -> None:
    pre(t)
    for rel, want in PROTECTED_HASHES.items():
        t.assertEqual(sha(ROOT / rel), want, rel)
    manifest = json.loads(read(HUD_MANIFEST))
    names = manifest.get("files") or manifest.get("hashes") or manifest
    count = 0
    for rel, want in names.items():
        if isinstance(want, str):
            path = ROOT / rel
            t.assertTrue(path.is_file(), rel)
            got = sha(path)
            if len(want) == 16:
                t.assertEqual(got, want, rel)
            count += 1
    t.assertEqual(count, 26, "HUD manifest has 26 read-only hashes")
    for pair in LANE_PAIRS:
        a, b = (ROOT / p for p in pair) if isinstance(pair, (list, tuple)) else (None, None)
        if a and b:
            t.assertEqual(a.read_bytes(), b.read_bytes(), str(pair))
    t.assertEqual(ROSTER.read_bytes(), (ROOT / "projects/hidden-gems/Shared/Roster.luau").read_bytes())
    t.assertEqual(sha(ART), sha(MAP_ART), "CardArt BETA/map byte-identical")
    t.assertEqual(len([p for p in CARD_ART_BETA.glob("*") if p.is_file()]), 1, "no new card art")
    t.assertEqual(len([p for p in CARD_ART_MAP.glob("*") if p.is_file()]) if CARD_ART_MAP.exists() else 0, 0, "no new card art")


def round13(t) -> None:
    pre(t)
    import test_count_mirror as mirror
    real, readme, feed = mirror.real_count(), mirror.readme_count(), mirror.feed_count()
    t.assertEqual(real, readme, "README count mirror must equal real suite")
    t.assertEqual(real, feed, "progress feed count mirror must equal real suite")
    prog = json.loads(read(PROGRESS))
    checks = "\n".join(str(x) for x in prog["checks"])
    t.assertIn("Pass 83", checks)
    t.assertIn("Python tests", checks)
    t.assertIn(f"# {real} tests, stdlib only", read(README))


def round14(t) -> None:
    pre(t)
    doc = read(DOC)
    for token in ("Target 1", "Target 2", "Target 3", "Target 4", "TEST ONLY", "0 Studio Play frames",
                  "no Studio writes", "no save", "no publish", "Pass 83"):
        t.assertIn(token, doc)
    for token in ("2 / 4 / 7 / 12 / 18", "8 / 8 / 8 / 7 / 5 / 7", "43/43", "0 unresolved"):
        t.assertIn(token, doc)


def round15(t) -> None:
    pre(t)
    doc = read(DOC)
    for gid, (card, live, label) in EXPECTED_DECISIONS.items():
        t.assertIn(gid, doc)
        t.assertIn(card, doc)
        t.assertIn(live, doc)
        t.assertIn(label, doc)
    t.assertIn("stale", doc.lower())
    t.assertIn("design change", doc.lower())
    t.assertIn("plain mismatch", doc.lower())
    t.assertIn("No plain mismatch", doc)


def round16(t) -> None:
    pre(t)
    doc = read(DOC)
    for token in ("Pickaxe.luau", "Tools.luau", "PickaxeJuice.luau", "Boofy", "26",
                  "palette", "fonts", "art contract", "21"):
        t.assertIn(token, doc)
    for token in ("ROSTER-1", "ROSTER-2", "ROSTER-3", "ROSTER-4"):
        t.assertIn(token, read(OWNER))


def round17(t) -> None:
    pre(t)
    p = run_proc(["scripts/test/card_roster_check.py", "--json"])
    t.assertEqual(p.returncode, 0, p.stderr)
    data = json.loads(p.stdout)
    t.assertTrue(data["ok"])
    t.assertEqual(data["total"], 43)
    t.assertEqual(len(data["girls"]), 43)
    t.assertEqual(data["errors"], [])


def round18(t) -> None:
    pre(t)
    p = run_proc(["scripts/test/test_card_roster_check.py"])
    t.assertEqual(p.returncode, 0, p.stdout + p.stderr)
    t.assertIn("Ran 3 tests", p.stderr + p.stdout)
    doc = read(DOC)
    t.assertIn("Pass", doc)
    t.assertIn("Fail", doc)
    t.assertIn("43", doc)


def round19(t) -> None:
    pre(t)
    readme = read(README)
    m = re.search(r"# (\d+) tests, stdlib only", readme)
    t.assertTrue(m)
    t.assertIn(f"Count mirror: `{m.group(1)}`", read(OWNER))
    p = run_proc(["scripts/test/card_roster_check.py"])
    t.assertEqual(p.returncode, 0, p.stdout + p.stderr)
    t.assertIn("ROSTER CHECK: OK", p.stdout)


def round20(t) -> None:
    pre(t)
    p = run_proc(["scripts/proof_ledger.py", "--check"])
    t.assertEqual(p.returncode, 0, p.stdout + p.stderr)
    t.assertIn("TEST ONLY", p.stdout)
    q = run_proc(["scripts/queue_check.py"])
    t.assertEqual(q.returncode, 0, q.stdout + q.stderr)
    s = run_proc(["scripts/test/card_lane_status.py"])
    t.assertEqual(s.returncode, 0, s.stdout + s.stderr)
    t.assertIn("CARD LANE STATUS: OK", s.stdout)
    c = run_proc(["scripts/test/card_roster_check.py"])
    t.assertEqual(c.returncode, 0, c.stdout + c.stderr)
    t.assertIn("ROSTER CHECK: OK", c.stdout)
    doc = read(DOC)
    for token in ("proof_ledger --check", "queue_check", "HEAD:main", "Pass 83"):
        t.assertIn(token, doc)


ROUNDS = [round01, round02, round03, round04, round05, round06, round07, round08, round09, round10,
          round11, round12, round13, round14, round15, round16, round17, round18, round19, round20]


def run_round(n: int, case) -> None:
    ROUNDS[n - 1](case)
