"""Pickaxe feel pass 103 round 15: stowed carry basis uses the measured per-tier grip X for every tier (TEST ONLY)."""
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
class PickaxeFeelPass103Round15Test(unittest.TestCase):
    def test_round_15_stowed_grip(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_103", ct)
        self.assertIn("FEEL_PASS_103", jt)
        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn("local tierC1X = tierGripXFor(state)", b)
        self.assertIn("if tierC1X ~= 1.265 then", b)
        self.assertIn("passC1X = tierC1X", b)
        self.assertGreaterEqual(b.count("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X"), 1)
        self.assertIn("local c1 = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X - passC1X) <= 0.001 then carryC1 else CFrame.new(passC1X, 0, 0)", b)
        self.assertLess(c.index("local function tierGripXFor"), c.index("local function carryBasis"))
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn('tool:GetAttribute("GripC1")', t)
        self.assertIn("gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("math.clamp(0.3833 * sx, 0.25, 1.5)", t)
        self.assertIn("math.clamp(0.3833 * length, 0.25, 1.5)", t)
        parity(self)
if __name__ == "__main__":
    unittest.main()
