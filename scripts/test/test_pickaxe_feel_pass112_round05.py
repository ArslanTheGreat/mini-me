"""Pickaxe feel pass 112 round 05: groups follow world order: spawn, plaza, bench, travel door, Great Tree, cave, deep, death, card, pickaxe (TEST ONLY)."""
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
class PickaxeFeelPass112Round05Test(unittest.TestCase):
    def test_round_05_world_order(self):
        linked(self)
        d, walk, phone, steps, psteps = parts()
        headers = ["## 1. Spawn and street", "## 2. Plaza", "## 3. Cutting House bench", "## 4. Travel door both ways", "## 5. Great Tree route with a full party", "## 6. Cave", "## 7. Deep zone", "## 8. Death and respawn", "## 9. Card page and a find", "## 10. Pickaxe basics"]
        pos = [d.index(h) for h in headers]
        self.assertEqual(pos, sorted(pos))
        for lo, hi, label in ((1, 8, "1. Spawn"), (9, 16, "2. Plaza"), (17, 20, "3. Bench"), (21, 28, "4. Door"), (29, 32, "5. Tree"), (33, 35, "6. Cave"), (36, 38, "7. Deep"), (39, 41, "8. Death"), (42, 46, "9. Card"), (47, 60, "10. Pickaxe")):
            nums = [int(s[0]) for s in steps if lo <= int(s[0]) <= hi]
            self.assertEqual(nums, list(range(lo, hi + 1)), label)
            self.assertIn(f"steps {lo}-{hi}", d)
if __name__ == "__main__":
    unittest.main()
