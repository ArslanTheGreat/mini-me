"""Pickaxe feel pass 103 round 13: five owned pickaxe GLBs have longest axis Y, not the protected X handle axis (TEST ONLY)."""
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
class PickaxeFeelPass103Round13Test(unittest.TestCase):
    def test_round_13_glb_axis(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_103", ct)
        self.assertIn("FEEL_PASS_103", jt)
        for key in ("starter", "steel", "titanium", "obsidian", "void"):
            info = glb_info(ASSETS / f"{key}.glb")
            self.assertEqual(info["longest"], "Y", key)
            self.assertGreater(info["native"][1], max(info["native"][0], info["native"][2]), key)
            self.assertAlmostEqual(info["height"], 1.15, places=4, msg=key)
            fitted_x = info["fitted"][0]
            protected_grip = 0.3833 * fitted_x
            real_grip = 0.3833 * 3.3
            self.assertLess(protected_grip, 0.1, key)
            self.assertGreater(real_grip - protected_grip, 1.0, key)
        p = txt(PICKAXE)
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", p)
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        for line in (
            "local sy = handle.Size.Y",
            "local sz = handle.Size.Z",
            "if length > sx then",
            "math.clamp(0.3833 * length, 0.25, 1.5)",
            "if measured and (not x or math.abs(x - measured) > 0.05) then",
        ):
            self.assertIn(line, t)
        parity(self)
if __name__ == "__main__":
    unittest.main()
