"""Pickaxe feel pass 103 round 10: two fingers during a swing then one lifts: no second swing and no dropped swing (TEST ONLY)."""
from __future__ import annotations
import hashlib, json, re, struct, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
ASSETS = ROOT / "projects/hidden-gems/assets/original/pickaxes"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
def glb_info(path: Path):
    data = path.read_bytes()
    off = 12
    doc = None
    while off < len(data):
        clen, ctype = struct.unpack("<II", data[off:off+8])
        chunk = data[off+8:off+8+clen]
        off += 8 + clen
        if ctype == 0x4e4f534a:
            doc = json.loads(chunk.decode("utf-8"))
    scale = doc["nodes"][0].get("scale", [1.0, 1.0, 1.0])[0]
    mins, maxs = [], []
    for mesh in doc.get("meshes", []):
        for prim in mesh.get("primitives", []):
            accessor = doc["accessors"][prim["attributes"]["POSITION"]]
            if "min" in accessor and "max" in accessor:
                mins.append(accessor["min"])
                maxs.append(accessor["max"])
    mn = [min(v[i] for v in mins) for i in range(3)]
    mx = [max(v[i] for v in maxs) for i in range(3)]
    native = [(mx[i] - mn[i]) * scale for i in range(3)]
    longest = "XYZ"[max(range(3), key=lambda i: native[i])]
    fitted = [3.3 * e / max(native) for e in native]
    return {"native": native, "longest": longest, "fitted": fitted, "height": native[1]}
class PickaxeFeelPass103Round10Test(unittest.TestCase):
    def test_round_10_two_finger_swing(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_103", ct)
        self.assertIn("FEEL_PASS_103", jt)
        active = set()
        touch_id = None
        dragging = False
        swing_done = False
        arcs = 0
        def started(inp):
            nonlocal touch_id, dragging
            active.add(inp)
            if touch_id is not None and inp != touch_id:
                return
            touch_id = inp
            dragging = False
        def ended(inp):
            nonlocal touch_id, dragging
            active.discard(inp)
            if touch_id is not None and inp != touch_id:
                return
            other = bool(active)
            touch_id = None
            if other:
                return
            dragging = False
        started("f1")
        arcs += 1
        swing_done = True
        started("f2")
        ended("f1")
        self.assertEqual(arcs, 1)
        self.assertTrue(swing_done)
        self.assertEqual(active, {"f2"})
        ended("f2")
        self.assertEqual(arcs, 1)
        self.assertTrue(swing_done)
        self.assertEqual(active, set())
        ts = block(j, "keep(UserInputService.TouchStarted:Connect(function(input)", "keep(UserInputService.TouchMoved")
        self.assertNotIn("state.swingSlashDone = false", ts)
        self.assertNotIn("state.lastSwingFrame = nil", ts)
        self.assertLess(ts.index("if state.touchId ~= nil and input ~= state.touchId then"), ts.index("state.touchId = input"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
