"""Card lane one-command status: lane pairs, drift and currency guards, count mirror, open owner items.

Run: python3 scripts/test/card_lane_status.py
TEST ONLY. Reads files only and writes nothing.
"""
from __future__ import annotations

import io
import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for _path in (str(ROOT), str(HERE)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from card_pass73_pin import LANE_PAIRS

BETA_ART_DEST = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
MAP_ART_DEST = ROOT / "projects" / "hidden-gems" / "assets" / "card-art"
BETA_IDS_FILE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArtIds.luau"


def art_files_line(beta_dest: Path | None = None, map_dest: Path | None = None,
                   ids_path: Path | None = None) -> str:
    """Print both numbers: art files present (BETA and map) and ids present in CardArtIds."""
    beta = beta_dest if beta_dest is not None else BETA_ART_DEST
    mapd = map_dest if map_dest is not None else MAP_ART_DEST
    ids_file = ids_path if ids_path is not None else BETA_IDS_FILE
    try:
        import card_art_check as checker
        ids = checker.girl_ids()
    except Exception:
        ids = []
    b = sum(1 for girl in ids if (beta / f"{girl}.jpg").is_file())
    m = sum(1 for girl in ids if (mapd / f"{girl}.jpg").is_file())
    total = len(ids) or 43
    try:
        import card_art_ids_check as coverage
        have = coverage.parse_ids(ids_file)
    except Exception:
        have = {}
    id_count = sum(1 for girl in ids if re.fullmatch(r"[1-9][0-9]*", str(have.get(girl, ""))))
    present = total if b == total and m == total else min(b, m)
    state = "art files present" if b == total and m == total else "art files NOT present yet"
    return (f"ART FILES {present}/{total}, IDS {id_count}/{total} - {state} "
            f"(BETA {b}/{total}, map {m}/{total}); ids {id_count}/{total} present, "
            f"{total - id_count} draw the fallback")


OPEN_OWNER_ITEMS = [
    "Save.hydrate rejects non-table cards (reported only, outside lane).",
    "HG_TalkOpen has no writer (reported only, outside lane).",
    "HUD toast 16 against server 14, server 14 is right (reported only, outside lane).",
    "TahaLaptop Studio Play checks owed: full card lane, Great Tree route/death/travel, card page overlay, older phone checks.",
]


def lane_pairs(root: Path | None = None):
    pairs = []
    for name, a, b in LANE_PAIRS:
        ok = a.is_file() and b.is_file() and a.read_bytes() == b.read_bytes()
        pairs.append((name, a, b, ok))
    return pairs


def run_guard(module_name: str) -> tuple[bool, str]:
    suite = unittest.defaultTestLoader.loadTestsFromName(module_name)
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=0).run(suite)
    detail = ""
    if not result.wasSuccessful():
        lines = [str(t) for t, _ in result.failures + result.errors]
        detail = "; ".join(lines)[:300] or "guard failed"
    return result.wasSuccessful(), detail


def report(pairs=None, quiet: bool = False) -> bool:
    pairs = pairs if pairs is not None else lane_pairs()

    def say(line: str) -> None:
        if not quiet:
            print(line)

    pair_ok = True
    for name, a, b, ok in pairs:
        say(f"PAIR {name}: {'SAME' if ok else 'DIFF'}")
        pair_ok = pair_ok and ok

    drift_ok, drift_detail = run_guard("test_card_pass64_drift_guard")
    say("DRIFT GUARD OK" if drift_ok else f"DRIFT GUARD FAIL: {drift_detail}")

    currency_ok, currency_detail = run_guard("test_card_pass68_currency_guard")
    if currency_ok:
        try:
            import card_pass68_guard as guard
            errs = guard.errors()
            if errs:
                currency_ok = False
                currency_detail = "; ".join(errs)[:300]
        except Exception as exc:  # pragma: no cover - defensive status path
            currency_ok = False
            currency_detail = str(exc)
    say("CURRENCY GUARD OK" if currency_ok else f"CURRENCY GUARD FAIL: {currency_detail}")

    count_ok = False
    count_line = ""
    try:
        import test_count_mirror as mirror
        real, readme, feed = mirror.real_count(), mirror.readme_count(), mirror.feed_count()
        count_ok = real == readme == feed
        count_line = f"COUNT MIRROR real={real} readme={readme} feed={feed} {'OK' if count_ok else 'FAIL'}"
    except Exception as exc:  # pragma: no cover - defensive status path
        count_line = f"COUNT MIRROR FAIL: {exc}"
    say(count_line)
    say("ART CONTRACT: docs/CARD-ART-CONTRACT.md - check dropped art with: "
        "python3 scripts/test/card_art_check.py <folder>")
    say(art_files_line())

    box_ok = False
    box_line = ""
    try:
        import card_box_check
        box_result = card_box_check.check()
        box_ok = bool(box_result.get("ok"))
        box_line = card_box_check.line(box_result)
    except Exception as exc:  # pragma: no cover - defensive status path
        box_ok = False
        box_line = f"CARD BOX CHECK: FAIL: {exc}"
    say(box_line)

    for i, item in enumerate(OPEN_OWNER_ITEMS, 1):
        say(f"OPEN OWNER ITEM {i}: {item}")

    ok = pair_ok and drift_ok and currency_ok and count_ok and box_ok
    summary = (
        f"CARD LANE STATUS: OK - {sum(1 for _, _, _, p in pairs if p)}/{len(pairs)} pairs SAME, "
        "drift guard OK, currency guard OK, count mirror OK, box check OK, "
        f"{len(OPEN_OWNER_ITEMS)} open owner items"
    ) if ok else "CARD LANE STATUS: FAIL - " + ", ".join(
        part for part, bad in (
            (f"{sum(1 for _, _, _, p in pairs if not p)} pair(s) DIFF", not pair_ok),
            ("drift guard FAIL", not drift_ok),
            ("currency guard FAIL", not currency_ok),
            ("count mirror FAIL", not count_ok),
            ("box check FAIL", not box_ok),
        ) if bad
    )
    if not quiet:
        print(summary)
    return ok


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    quiet = "--quiet" in argv
    ok = report(pairs=lane_pairs(), quiet=quiet)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
