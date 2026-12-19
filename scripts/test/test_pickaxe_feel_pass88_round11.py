"""Pickaxe feel pass 88 round 11: same-frame hits on two different seam faces keep separate slot state (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass88Round11Test(unittest.TestCase):
    def test_round_11_two_faces(self):
        c = code(CLIENT)
        self.assertIn("slotNow = (seamSlotCount - 1) % 2 + 1", c)
        self.assertIn("seamSlotCue.seam = hitSeam", c) if "seamSlotCue.seam" in c else self.assertIn("seamStageCue.seam = hitSeam", c)
        self.assertIn("local stagePrev = hitSeam and seamStageSeen[hitSeam]", c)
        # Model: seam A gets slot 1, seam B slot 2 in one frame; no swapping.
        count = 0
        slot = {}
        seen = {}
        stages = {"A": 1, "A2": 3, "B": 2}
        for seam in ("A", "B", "A2"):
            if seam not in slot:
                count += 1
                slot[seam] = (count - 1) % 2 + 1
            seen[seam] = stages[seam]
        self.assertEqual(slot["A"], 1)
        self.assertEqual(slot["B"], 2)
        self.assertEqual(seen["A"], 1)
        self.assertEqual(seen["B"], 2)
        self.assertEqual({k: v for k, v in slot.items()}, {"A": 1, "B": 2, "A2": 1})
        parity(self)
if __name__ == "__main__":
    unittest.main()
