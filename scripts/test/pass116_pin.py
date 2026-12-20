"""Shared pins for Pickaxe Feel Pass 116 unused-module classification (TEST ONLY)."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/UNUSED-MODULES.md"
OWNER = ROOT / "docs/OWNER-DECISIONS.md"
WRAPPER = ROOT / "scripts/luau_audits.py"
MODULE_AUDIT = ROOT / "scripts/test/luau_module_audit.py"
BUCK = ROOT / "docs/BUCK-HANDOFF.md"
CURRENT = ROOT / "docs/CURRENT-STATE.md"
WHERE = ROOT / "docs/WHERE-WE-ARE.md"
BOARD = ROOT / "BOARD-BUFFY.md"
QUEUE = ROOT / "plans/QUEUE-REPO.md"
LEDGER = ROOT / "docs/PROOF-LEDGER.md"
README = ROOT / "README.md"
LOG114 = ROOT / "captures/pickaxe-feel-pass114/module-audit.log"
CAP = ROOT / "captures/pickaxe-feel-pass116"

EXPECTED_TESTS = 11443
COUNTS = {"direct": 125, "tests": 59, "runtime": 4, "unreferenced": 37, "total": 225}
SAFE_COUNT = 12
OLD_COPIES = [
    "projects/hidden-gems/Client/Chibi.luau",
    "projects/hidden-gems-beta/src/server/FindGround.luau",
    "projects/hidden-gems-beta/src/server/MineMap.luau",
    "projects/hidden-gems-beta/src/server/Shop.luau",
    "projects/hidden-gems-beta/src/server/VaultDress.luau",
    "projects/hidden-gems-beta/src/server/VaultFix.luau",
    "projects/hidden-gems-beta/src/server/VaultSurfaces.luau",
]
LEFTOVER = [
    "projects/hidden-gems/Shared/HGDebug.luau",
    "projects/hidden-gems/Shared/HG_WriteProbe.luau",
    "projects/hidden-gems/Shared/MapOre.luau",
    "projects/hidden-gems/assets/original/pickaxe-swing/rbxmx-to-rbxm.luau",
    "projects/hidden-gems/Server/DebugProbe.luau",
    "projects/hidden-gems-beta/src/server/DebugProbe.luau",
    "projects/hidden-gems/Server/FindTruth.luau",
    "projects/hidden-gems-beta/src/server/FindTruth.luau",
    "projects/hidden-gems/Server/FloorPatch.luau",
    "projects/hidden-gems-beta/src/server/FloorPatch.luau",
    "projects/hidden-gems/Server/RouteScan.luau",
    "projects/hidden-gems-beta/src/server/RouteScan.luau",
]
PARKED = [
    "projects/hidden-gems/Client/FootIK.luau",
    "projects/hidden-gems-beta/src/client/FootIK.luau",
    "projects/hidden-gems/Server/PickaxeOwn.luau",
    "projects/hidden-gems-beta/src/server/PickaxeOwn.luau",
    "projects/hidden-gems/Shared/Chibi.luau",
    "projects/hidden-gems-beta/src/shared/Chibi.luau",
    "projects/hidden-gems/Shared/PickaxeIK.luau",
    "projects/hidden-gems-beta/src/shared/PickaxeIK.luau",
    "projects/hidden-gems/Shared/PickaxeMotorChain.luau",
    "projects/hidden-gems-beta/src/shared/PickaxeMotorChain.luau",
    "projects/hidden-gems/Shared/RigPart.luau",
    "projects/hidden-gems-beta/src/shared/RigPart.luau",
    "projects/hidden-gems/Shared/WalkClip.luau",
    "projects/hidden-gems-beta/src/shared/WalkClip.luau",
    "projects/hidden-gems/Shared/Zones.luau",
    "projects/hidden-gems-beta/src/shared/Zones.luau",
    "projects/hidden-gems/Shared/MovementClips.luau",
    "projects/hidden-gems-beta/src/shared/MovementClips.luau",
]
RUNTIME = [
    "projects/hidden-gems-beta/src/shared/GemkinData.luau",
    "projects/hidden-gems/Shared/GemkinData.luau",
    "projects/hidden-gems-beta/src/server/SeamRush.luau",
    "projects/hidden-gems-beta/src/server/VillageCavern.luau",
]

def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def summary() -> str:
    doc = txt(OWNER)
    return doc[doc.index("## One screen summary"):doc.index("## 1. CURVE")]

def owner_section(label: str) -> str:
    doc = txt(OWNER)
    m = re.search(r"^## \d+\. " + re.escape(label) + r" - .*?$", doc, re.M)
    if not m:
        return ""
    rest = doc[m.end():]
    n = re.search(r"^## \d+\. ", rest, re.M)
    return rest[:n.start()] if n else rest

def labels() -> list[str]:
    return re.findall(r"^## \d+\. ([A-Z0-9-]+) - ", txt(OWNER), re.M)

def unused_lines() -> list[str]:
    return [line[len("UNUSED "):] for line in txt(LOG114).splitlines() if line.startswith("UNUSED ")]
