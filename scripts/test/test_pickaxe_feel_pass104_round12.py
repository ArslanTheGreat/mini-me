"""Pickaxe feel pass 104 round 12: target 4: missing template helper checks MeshPart under pcall and reports once per tier (TEST ONLY)."""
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
class PickaxeFeelPass104Round12Test(unittest.TestCase):
    def test_round_12_report_once(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_104", ct)
        self.assertIn("FEEL_PASS_104", jt)
        h = block(c, "local function meshTemplatePresent(templateName): boolean", "local function tierKeyFor(tool)")
        self.assertIn("local TIER_MISSING_REPORT = {}", c)
        self.assertIn("pcall(function()", h)
        self.assertIn('ReplicatedStorage:FindFirstChild("ToolMeshes")', h)
        self.assertIn("part:IsA(\"MeshPart\")", h)
        self.assertIn("if TIER_MISSING_REPORT[tierNow] then", h)
        self.assertIn("TIER_MISSING_REPORT[tierNow] = true", h)
        self.assertIn("[Carry] feel pass 104: tier %s missing MeshPart ReplicatedStorage.ToolMeshes.%s; part fallback stands, no invisible pickaxe", h)
        self.assertIn("TIER_BORROW[tierNow] or tierNow", h)
        self.assertIn("tool:GetAttribute(\"MeshTemplate\")", h)
        reports = {}
        def report(tier, present):
            if tier in reports or present:
                return False
            reports[tier] = True
            return True
        self.assertTrue(report("uranium", False))
        self.assertFalse(report("uranium", False))
        self.assertTrue(report("crystal", False))
        self.assertFalse(report("crystal", False))
        self.assertEqual(len(reports), 2)
        self.assertFalse(report("wood", True))
        self.assertEqual(len(reports), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
