"""Pickaxe feel pass 112 round 03: every step has a device tag and one expected result; 16 phone and 44 laptop or both (TEST ONLY)."""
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
class PickaxeFeelPass112Round03Test(unittest.TestCase):
    def test_round_03_tags_expected(self):
        linked(self)
        d, walk, phone, steps, psteps = parts()
        tags = [s[1] for s in steps]
        self.assertEqual(tags.count("Phone"), 16)
        self.assertEqual(tags.count("Laptop") + tags.count("Both"), 44)
        self.assertTrue(all(s[3].strip() for s in steps))
        self.assertIn("Tags: **[Laptop]** = laptop only, **[Phone]** = phone only, **[Both]** = either device", d)
if __name__ == "__main__":
    unittest.main()
