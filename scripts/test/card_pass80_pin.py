"""Shared reads for Card Audit Pass 80: seven card text taste calls in OWNER-DECISIONS."""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT as R79, REPORT as REPORT79, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, read)  # noqa: F401

DOC = ROOT / "docs" / "OWNER-DECISIONS.md"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS80.md"
CAPTURES = ROOT / "captures" / "card-audit-pass80"
BOARD = ROOT / "BOARD-BUFFY.md"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BUCK = ROOT / "docs" / "BUCK-HANDOFF.md"
CURRENT = ROOT / "docs" / "CURRENT-STATE.md"
PROGRESS = ROOT / "projects" / "hidden-gems" / "progress.json"
CARD_ART_BETA = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
CARD_ART_MAP = ROOT / "projects" / "hidden-gems" / "assets" / "card-art"
README = ROOT / "README.md"

OLD_LABELS = ["CURVE", "GRIP", "PRINTS", "BUILD", "MINE-HIT", "MINE-DRAG", "MINE-RESET", "SYNC",
              "ART", "SPACING", "TOAST", "GEMKIN", "SAVE", "TALK", "AWARD", "SHAPE"]
NEW_LABELS = ["TEXT-CASE", "TEXT-ROLE", "TEXT-BOND", "TEXT-HINT", "TEXT-DASH", "TEXT-PLACE", "TEXT-HERIT"]
ALL_LABELS = OLD_LABELS + NEW_LABELS
FIXED_LABELS = ["TEXT-ROLE", "TEXT-DASH", "TEXT-PLACE"]
OPEN_NEW = ["TEXT-CASE", "TEXT-BOND", "TEXT-HINT", "TEXT-HERIT"]

# Base 42362e9e3 hashes: docs-only pass must not edit any game source.
SOURCE_HASHES = {
    "projects/hidden-gems-beta/src/shared/CardArt.luau": "a3e6baa7f86bf035",
    "projects/hidden-gems/Shared/CardArt.luau": "a3e6baa7f86bf035",
    "projects/hidden-gems-beta/src/shared/Roster.luau": "3c3c53c21d9e0388",
    "projects/hidden-gems/Shared/Roster.luau": "3c3c53c21d9e0388",
    "projects/hidden-gems-beta/src/server/GirlCards.luau": "1cabb21acfe1ca1e",
    "projects/hidden-gems/Server/GirlCards.luau": "1cabb21acfe1ca1e",
    "projects/hidden-gems-beta/src/server/FindTruth.luau": "5501aecdcd704217",
    "projects/hidden-gems/Server/FindTruth.luau": "5501aecdcd704217",
    "projects/hidden-gems-beta/src/server/FindGround.luau": "4142dcac57450abc",
    "projects/hidden-gems/Server/FindGround.luau": "4142dcac57450abc",
    "projects/hidden-gems-beta/src/shared/Pickaxe.luau": "153f021c0278137f",
    "projects/hidden-gems/Shared/Pickaxe.luau": "153f021c0278137f",
    "projects/hidden-gems-beta/src/shared/Tools.luau": "9fd4a447163c380d",
    "projects/hidden-gems/Shared/Tools.luau": "9fd4a447163c380d",
    "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau": "3a55f902fdc2262a",
    "projects/hidden-gems/Shared/PickaxeJuice.luau": "3a55f902fdc2262a",
}


def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def section(label: str) -> str:
    doc = txt(DOC)
    m = re.search(r"^## \d+\. " + re.escape(label) + r" - .*?$", doc, re.M)
    if not m:
        return ""
    rest = doc[m.end():]
    n = re.search(r"^## \d+\. ", rest, re.M)
    return rest[:n.start()] if n else rest


def sections() -> list[str]:
    doc = txt(DOC)
    parts = re.split(r"(?m)^## (?=\d+\. )", doc)
    return [p for p in parts[1:] if re.match(r"\d+\. ", p)]


def labels() -> list[str]:
    return re.findall(r"^## \d+\. ([A-Z0-9-]+) - ", txt(DOC), re.M)


def summary() -> str:
    doc = txt(DOC)
    start = doc.index("## One screen summary")
    end = doc.index("## 1. CURVE")
    return doc[start:end]
