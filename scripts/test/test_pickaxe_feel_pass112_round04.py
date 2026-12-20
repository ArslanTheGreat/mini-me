"""Pickaxe feel pass 112 round 04: failure reporting is by step number with a clear example (TEST ONLY)."""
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
    walk = d.split("## Phone-only sitting")[0]
    phone = d.split("## Phone-only sitting")[1].split("## Where these steps come from")[0]
    steps = re.findall(r"^- \[ \] \*\*Step (\d+) \[(Laptop|Phone|Both)\]\*\* (.+?) \*\*Expected:\*\* (.+)$", walk, re.M)
    psteps = re.findall(r"^- \[ \] \*\*Step (\d+)\*\* (.+?) \*\*Expected:\*\* (.+)$", phone, re.M)
    return d, walk, phone, steps, psteps
def linked(t):
    t.assertTrue(DOC.exists(), "Studio Play pack missing")
    for path, name in ((OWNER, "OWNER-DECISIONS"), (BUCK, "BUCK-HANDOFF"), (CURRENT, "CURRENT-STATE")):
        t.assertIn("STUDIO-PLAY-PACK.md", txt(path), name + " link missing")
    top = txt(BOARD)
    first = top[top.index("### ["):]
    block = first.split("\n\n")[1]
    t.assertIn("STUDIO-PLAY-PACK.md", block, "board heading does not point at pack")
class PickaxeFeelPass112Round04Test(unittest.TestCase):
    def test_round_04_failure_report(self):
        linked(self)
        d, walk, phone, steps, psteps = parts()
        self.assertIn("report only the step number and what you saw", d)
        self.assertIn("step 14: reveal played twice", d)
        self.assertIn("step 24: two wait lines showed", d)
if __name__ == "__main__":
    unittest.main()
