"""Pickaxe feel pass 112 round 19: docs guards: no player source, protected file, ladder, card art or Gemkin data changed (TEST ONLY)."""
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
class PickaxeFeelPass112Round19Test(unittest.TestCase):
    def test_round_19_guards(self):
        linked(self)
        d, walk, phone, steps, psteps = parts()
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "8c60774110486de2")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "5d12a3da7253bdc5")
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        for path in (CARRY, CLIENT, JUICE, PICKAXE, MINELIFE, SAVE, PHYSICAL, LADDER, GEMKIN_M, GEMKIN_P):
            self.assertNotIn("FEEL_PASS_112", txt(path))
        self.assertIn('price = 0, exp = 0, speed = 1.00, gap = 0.900', txt(LADDER))
        self.assertIn('price = 48000, exp = 3000, speed = 1.28, gap = 0.703', txt(LADDER))
        self.assertIn("no player source, protected file, card art, Gemkin data or ladder changed", d)
        self.assertIn("Boofy HUD files untouched", d)
if __name__ == "__main__":
    unittest.main()
