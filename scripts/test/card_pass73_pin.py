"""Shared reads and models for Card Audit Pass 73: lane close-out proof, repeat suite, mirrors and Arslan summary."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    read, mirror, between, roster_rows,
)

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS73.md"
E2E = ROOT / "scripts" / "test" / "card_pass73_e2e.py"
CAPTURES = ROOT / "captures" / "card-audit-pass73"

BETA_ROOT = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP_ROOT = ROOT / "projects" / "hidden-gems"
LANE_PAIRS = [
    ("CardArt", BETA_ROOT / "shared" / "CardArt.luau", MAP_ROOT / "Shared" / "CardArt.luau"),
    ("CardArtIds", BETA_ROOT / "shared" / "CardArtIds.luau", MAP_ROOT / "Shared" / "CardArtIds.luau"),
    ("GirlCardsClient", BETA_ROOT / "client" / "GirlCardsClient.luau", MAP_ROOT / "Client" / "GirlCardsClient.luau"),
    ("GirlCompanions", BETA_ROOT / "client" / "GirlCompanions.luau", MAP_ROOT / "Client" / "GirlCompanions.luau"),
    ("GirlCards", BETA_ROOT / "server" / "GirlCards.luau", MAP_ROOT / "Server" / "GirlCards.luau"),
    ("FindTruth", BETA_ROOT / "server" / "FindTruth.luau", MAP_ROOT / "Server" / "FindTruth.luau"),
    ("FindGround", BETA_ROOT / "server" / "FindGround.luau", MAP_ROOT / "Server" / "FindGround.luau"),
    ("Roster", BETA_ROOT / "shared" / "Roster.luau", MAP_ROOT / "Shared" / "Roster.luau"),
]
STEPS = ["cold_boot", "page_open", "filter_switch", "take_find", "reveal", "party_swap", "hide_with_b", "persist", "rejoin"]


def doc_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS73.md must exist with the pass 73 report")
    return read(REPORT)


def e2e_text(case) -> str:
    case.assertTrue(E2E.is_file(), "scripts/test/card_pass73_e2e.py must exist for the one end-to-end run")
    return read(E2E)


def e2e_run() -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(E2E)], cwd=ROOT, text=True, capture_output=True, timeout=120)


def mirror_pairs() -> list[tuple[str, Path, Path, bool]]:
    return [(name, a, b, a.read_bytes() == b.read_bytes()) for name, a, b in LANE_PAIRS]


def suite_counts(text: str) -> tuple[int | None, int | None]:
    ran = re.search(r"Ran (\d+) tests", text)
    ok = re.search(r"OK \(skipped=(\d+)\)", text)
    if not ok:
        ok = re.search(r"OK\s*$", text, re.M)
        return (int(ran.group(1)) if ran else None, 0 if ok else None)
    return (int(ran.group(1)) if ran else None, int(ok.group(1)))


def summary_section(doc: str) -> str:
    marker = "## For Arslan"
    if marker not in doc:
        return ""
    body = doc.split(marker, 1)[1]
    return body.split("\n## ", 1)[0]


def stub_profile(rows: list[dict[str, str]], starter: str = "mica") -> dict:
    """Model server blank(): starter met, every roster row has zero bond, card mode and not revealed."""
    return {
        "met": {starter: True},
        "bond": {r["id"]: 0 for r in rows},
        "mode": {r["id"]: "card" for r in rows},
        "revealed": {r["id"]: False for r in rows},
        "party": [starter],
    }


def clean_party(list_: list[str], met: dict[str, bool], rows: list[dict[str, str]], max_party: int = 3, fallback: bool = True) -> list[str]:
    known = {r["id"] for r in rows}
    out: list[str] = []
    for gid in list_:
        if isinstance(gid, str) and gid and gid in known and not met.get(gid) and gid != "mica":
            continue
        if isinstance(gid, str) and gid and gid in known and gid not in out and len(out) < max_party:
            out.append(gid)
    if not out and fallback:
        out = ["mica"]
    return out


def saved_model(profile: dict, rows: list[dict[str, str]]) -> dict:
    """Model GirlCards.saved(player): hydrate profile.cards, keep starter met, clean party against met."""
    cards = profile.get("cards")
    if not isinstance(cards, dict):
        cards = stub_profile(rows)
    ids = [r["id"] for r in rows]
    met = {gid: bool((cards.get("met") or {}).get(gid)) for gid in ids}
    met["mica"] = True
    bond = {gid: int((cards.get("bond") or {}).get(gid, 0) or 0) for gid in ids}
    revealed = {gid: bool((cards.get("revealed") or {}).get(gid)) for gid in ids}
    party = clean_party(list(cards.get("party") or []), met, rows, fallback=True)
    return {"met": met, "bond": bond, "mode": {gid: "card" for gid in ids}, "revealed": revealed, "party": party}


def copy_persist(cards: dict, profile: dict) -> dict:
    """Model persist(player): Save.push then Save.save writes a deep copy of profile.cards."""
    profile["cards"] = {
        "met": dict(cards["met"]),
        "bond": dict(cards["bond"]),
        "mode": dict(cards["mode"]),
        "revealed": dict(cards["revealed"]),
        "party": list(cards["party"]),
    }
    return profile


def target_row(rows: list[dict[str, str]], gid: str = "anwe") -> dict[str, str]:
    for r in rows:
        if r["id"] == gid:
            return r
    raise KeyError(gid)
