"""Pickaxe feel pass 84 round 05: rapid hit numbers spread around the hit point (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def server_points(pick, hits_before):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    return points
class PickaxeFeelPass84Round05Test(unittest.TestCase):
    def test_round_05_spread(self):
        c = code(CLIENT)
        self.assertIn("local NUMBER_SPREAD = {", c)
        tbl = c[c.index("local NUMBER_SPREAD = {"):]
        tbl = tbl[:tbl.index(chr(10) + "}") + 2]
        rows = re.findall(r"Vector3.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", tbl)
        self.assertGreaterEqual(len(rows), 6)
        vecs = [tuple(float(x) for x in r) for r in rows]
        self.assertEqual(len(set(vecs)), len(vecs))
        self.assertEqual(vecs[0], (0.0, 0.0, 0.0))
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("state.numberSerial = (if type(state.numberSerial) == \"number\"", fl)
        self.assertIn("local numberAt = numberOrigin(at, state.numberSerial, phoneNow())", fl)
        self.assertIn("host.CFrame = CFrame.new(numberAt)", fl)
        # Rapid hits at the same spot take different offsets; six in a row all differ.
        offsets = [vecs[i % len(vecs)] for i in range(6)]
        self.assertEqual(len(set(offsets)), 6)
        self.assertNotIn((0.0, 0.0, 0.0), offsets[1:])
        parity(self)
if __name__ == "__main__":
    unittest.main()
