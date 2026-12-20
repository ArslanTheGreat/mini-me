"""Pickaxe feel pass 104 round 02: target 1: all five owned GLBs are Y-long and protected size.X gives 0.09630 to 0.09928 (TEST ONLY)."""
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
TIERS = BETA / "shared/PickaxeTiers.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
CONFIG = BETA / "shared/Config.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS104.md"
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
BORROW = {"wood": "starter", "stone": "starter", "copper": "steel", "iron": "steel", "gold": "titanium", "crystal": "titanium", "obsidian": "obsidian", "uranium": "void"}
def grip_x(size, grip_attr=None):
    sx, sy, sz = size
    length = sx
    if sy > length:
        length = sy
    if sz > length:
        length = sz
    base = min(1.5, max(0.25, 0.3833 * sx))
    measured = base
    if length > sx:
        measured = min(1.5, max(0.25, 0.3833 * length))
    x = grip_attr if grip_attr is not None else base
    if measured is not None and (x is None or abs(x - measured) > 0.05):
        x = measured
    return x, measured, length
class PickaxeFeelPass104Round02Test(unittest.TestCase):
    def test_round_02_glb_axis(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_104", ct)
        self.assertIn("FEEL_PASS_104", jt)
        p = txt(PICKAXE)
        self.assertIn("Pickaxe.GRIP_FROM_CENTRE = 0.5 - (Pickaxe.GRIP_FROM_BUTT_M / Pickaxe.MESH_LENGTH_M)", p)
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", p)
        got = {}
        for key in ("starter", "steel", "titanium", "obsidian", "void"):
            info = glb_info(ASSETS / f"{key}.glb")
            self.assertEqual(info["longest"], "Y", key)
            self.assertAlmostEqual(info["fitted"][1], 3.3, places=5)
            got[key] = (info, 0.3833 * info["fitted"][0])
        self.assertAlmostEqual(min(v[1] for v in got.values()), 0.09630, places=5)
        self.assertAlmostEqual(max(v[1] for v in got.values()), 0.09928, places=5)
        self.assertAlmostEqual(0.3833 * 3.3, 1.26489, places=5)
        parity(self)
if __name__ == "__main__":
    unittest.main()
