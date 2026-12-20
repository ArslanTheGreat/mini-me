"""Pickaxe feel pass 112 round 14: pickaxe basics steps cover carry, three-swing pattern, hold check, gaps, pitch, reach, grip, fallback, swaps, lantern, rejoin, output and seam (TEST ONLY)."""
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
class PickaxeFeelPass112Round14Test(unittest.TestCase):
    def test_round_14_pickaxe_basics(self):
        linked(self)
        d, walk, phone, steps, psteps = parts()
        chunk = "\n".join(" ".join(s) for s in steps if 47 <= int(s[0]) <= 60)
        for needle in ("wood pickaxe", "rests on the shoulder", "straight down, left diagonal, right diagonal", "one click makes one arc and one hit", "Hold the mouse button", "MINE-HIT", "0.703 s uranium", "no beat is skipped", "higher pitch and smaller arc", "every neighbour pair differs", "13.0 hits and 13.2 never hits", "20% bigger", "eight tiers in hand", "GRIP", "missing MeshPart", "visible part fallback", "30 times in 10 seconds", "lantern, then bare hand", "leave the game at once", "ready lines once per session", "tagged fault twice in one second", "PRINTS", "no marker, feel pass tag or ready token", "carry and swing all eight tiers"):
            self.assertIn(needle, chunk)
if __name__ == "__main__":
    unittest.main()
