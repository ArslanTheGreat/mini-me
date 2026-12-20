"""Pickaxe feel pass 104 round 03: target 1: per-tier documented fitted sizes and current protected C1 X match the GLB numbers (TEST ONLY)."""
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
class PickaxeFeelPass104Round03Test(unittest.TestCase):
    def test_round_03_tier_table(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_104", ct)
        self.assertIn("FEEL_PASS_104", jt)
        doc = txt(DOC)
        rows = {
            "wood": ("starter", 0.25480, 1.61345, 0.09767),
            "stone": ("starter", 0.25480, 1.61345, 0.09767),
            "copper": ("steel", 0.25577, 1.66585, 0.09804),
            "iron": ("steel", 0.25577, 1.66585, 0.09804),
            "gold": ("titanium", 0.25901, 1.74013, 0.09928),
            "crystal": ("titanium", 0.25901, 1.74013, 0.09928),
            "obsidian": ("obsidian", 0.25123, 1.65583, 0.09630),
            "uranium": ("void", 0.25409, 1.73407, 0.09739),
        }
        for tier, (mesh, sx, sz, c1) in rows.items():
            info = glb_info(ASSETS / f"{mesh}.glb")
            self.assertAlmostEqual(info["fitted"][0], sx, places=5)
            self.assertAlmostEqual(info["fitted"][1], 3.3, places=5)
            self.assertAlmostEqual(info["fitted"][2], sz, places=5)
            self.assertAlmostEqual(0.3833 * info["fitted"][0], c1, places=5)
            self.assertIn(f"| {tier} | {mesh} |", doc)
            self.assertIn(f"{sx:.5f} | 3.30000 | {sz:.5f} | {c1:.5f}", doc)
        self.assertEqual(set(rows), set(BORROW))
        self.assertEqual({k: rows[k][0] for k in rows}, BORROW)
        parity(self)
if __name__ == "__main__":
    unittest.main()
