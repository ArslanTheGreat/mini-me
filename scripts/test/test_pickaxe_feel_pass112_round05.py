"""Pickaxe feel pass 112 round 05: sitting 1 follows world order from spawn and street to the pickaxe check (TEST ONLY)."""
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
class PickaxeFeelPass112Round05Test(unittest.TestCase):
    def test_round_05_world_order(self):
        linked(self)
        d, steps = parts()
        headers = ["### Spawn and street sound (steps 1-3)", "### Plaza (steps 4-6)", "### Cutting House bench and indoor bed (steps 7-8)", "### One travel door out and back (steps 9-10)", "### Great Tree route with a full party (steps 11-12)", "### Cave and deep zone (steps 13-14)", "### One death and respawn (step 15)", "### Pickaxe check (steps 16-18)"]
        pos = [d.index(h) for h in headers]
        self.assertEqual(pos, sorted(pos))
        laptop = d[d.index("## Sitting 1"):d.index("## Sitting 2")]
        self.assertEqual([int(s[0]) for s in steps if 1 <= int(s[0]) <= 18], list(range(1, 19)))
        self.assertEqual(laptop.count("- [ ] **Step "), 18)
if __name__ == "__main__":
    unittest.main()
