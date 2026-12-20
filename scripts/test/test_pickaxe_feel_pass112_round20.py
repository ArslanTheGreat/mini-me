"""Pickaxe feel pass 112 round 20: pack says only a real Studio Play run can close the items and keeps the guard lines (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
DOC = ROOT / "docs/STUDIO-PLAY-PACK.md"
OWNER = ROOT / "docs/OWNER-DECISIONS.md"
BUCK = ROOT / "docs/BUCK-HANDOFF.md"
CURRENT = ROOT / "docs/CURRENT-STATE.md"
BOARD = ROOT / "BOARD-BUFFY.md"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
SAVE = BETA / "server/Save.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
GEMKIN_M = BETA / "shared/GemkinMining.luau"
GEMKIN_P = BETA / "shared/GemkinPools.luau"
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parts():
    d = txt(DOC)
    steps = re.findall(r"^- \[ \] \*\*Step (\d+)\*\* (.+?) \*\*Expected:\*\* (.+)$", d, re.M)
    return d, steps
def section(d, start, end):
    return d[d.index(start):d.index(end)]
def linked(t):
    t.assertTrue(DOC.exists(), "Studio Play pack missing")
    for path, name in ((OWNER, "OWNER-DECISIONS"), (BUCK, "BUCK-HANDOFF"), (CURRENT, "CURRENT-STATE")):
        t.assertIn("STUDIO-PLAY-PACK.md", txt(path), name + " link missing")
    top = txt(BOARD)
    first = top[top.index("### ["):]
    block = first.split("\n\n")[1]
    t.assertIn("STUDIO-PLAY-PACK.md", block, "board heading does not point at pack")
    t.assertIn("FROM: BUCK", first.splitlines()[0])
    t.assertIn("CST", first.splitlines()[0])
class PickaxeFeelPass112Round20Test(unittest.TestCase):
    def test_round_20_closure(self):
        linked(self)
        d, steps = parts()
        self.assertIn("Only a real Studio Play run can close these owed items", d)
        self.assertIn("Boofy HUD files untouched", d)
        self.assertIn("no player source, protected file, card art, Gemkin data or ladder changed", d)
        doc_sources = [p for p in (ROOT / "projects/hidden-gems-beta/src").rglob("*.luau") if "FEEL_PASS_112" in txt(p)]
        self.assertEqual(doc_sources, [])
if __name__ == "__main__":
    unittest.main()
