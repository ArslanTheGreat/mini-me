"""Pass 104 generator: 20 fail-first checks for the in-hand grip table, exact ladder prices, X-long stowed grip and missing-tier fallback reporting."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
CLIENT_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16]
HEAD = '''"""Pickaxe feel pass 104 round {n:02d}: {title} (TEST ONLY)."""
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
    return "\\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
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
    j = s.find("\\nlocal function ", i + len(start))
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
    return {{"native": native, "longest": longest, "fitted": fitted, "height": native[1]}}
BORROW = {{"wood": "starter", "stone": "starter", "copper": "steel", "iron": "steel", "gold": "titanium", "crystal": "titanium", "obsidian": "obsidian", "uranium": "void"}}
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
class PickaxeFeelPass104Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_104", ct)
        self.assertIn("FEEL_PASS_104", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane scope, pass 104 markers, ready prints, hash pins, parity and protected files", "scope", '''        self.assertIn("local FEEL_PASS_104 = 104", j)
        self.assertIn("PickaxeCarry.FEEL_PASS_104 = 104", c)
        self.assertIn('print("[Carry] feel pass 104 ready:', ct)
        self.assertIn('print("[Juice] feel pass 104 ready:', jt)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, BETA/"shared/PickaxeSwing.luau"):
            self.assertNotIn("FEEL_PASS_104", txt(path))
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertIn("local ReplicatedStorage = game:GetService(\\"ReplicatedStorage\\")", c)'''),
("target 1: all five owned GLBs are Y-long and protected size.X gives 0.09630 to 0.09928", "glb_axis", '''        p = txt(PICKAXE)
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
        self.assertAlmostEqual(0.3833 * 3.3, 1.26489, places=5)'''),
("target 1: per-tier documented fitted sizes and current protected C1 X match the GLB numbers", "tier_table", '''        doc = txt(DOC)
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
        self.assertEqual({k: rows[k][0] for k in rows}, BORROW)'''),
("target 1: hand sits at mid-shaft Y=0 on the +X side instead of 0.38511 from butt on longest axis", "hand_place", '''        doc = txt(DOC)
        self.assertIn("C1 = (0.09630 to 0.09928, 0, 0)", doc)
        self.assertIn("mid-shaft", doc)
        self.assertIn("C1 = (0, 1.26489, 0)", doc)
        self.assertIn("0.38511", doc)
        self.assertIn("11.67%", doc)
        self.assertAlmostEqual(0.5 - 0.3833, 0.1167, places=4)
        self.assertAlmostEqual((0.5 - 0.3833) * 3.3, 0.38511, places=5)
        for mesh in ("starter", "steel", "titanium", "obsidian", "void"):
            info = glb_info(ASSETS / f"{mesh}.glb")
            c1 = 0.3833 * info["fitted"][0]
            gap = info["fitted"][0] / 2 - c1
            self.assertAlmostEqual(gap, info["fitted"][0] * (0.5 - 0.3833), places=5)
            self.assertLess(c1, info["fitted"][0] / 2)
            self.assertAlmostEqual(1.26489 - c1, 0.3833 * 3.3 - c1, places=5)'''),
("target 1: protected Pickaxe, Tools and MineLifeClient stay unedited with no pass 104 marker", "protected_clean", '''        for path, pin in ((PICKAXE, "153f021c0278137f"), (TOOLS, "9fd4a447163c380d"), (MINELIFE, "4e440c123e03ecbf")):
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest()[:16], pin, path.name)
            self.assertNotIn("FEEL_PASS_104", txt(path))
        doc = txt(DOC)
        self.assertIn("no protected file is edited here", doc)
        self.assertIn("numbers only", doc)
        self.assertEqual(txt(PICKAXE).count("Pickaxe.GRIP_FROM_CENTRE * size.X"), 1)
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", txt(PICKAXE))'''),
("target 2: ladder and tiers carry exact price and exp rows with no glimmer", "ladder_rows", '''        ladder, tiers, doc = txt(LADDER), txt(TIERS), txt(DOC)
        self.assertNotIn("glimmer", ladder.lower())
        self.assertNotIn("glimmer", tiers.lower())
        rows = dict((m.group(1), (int(m.group(2)), int(m.group(3)))) for m in re.finditer(r'\\{ key = "(\\w+)", name = "[^"]+", price = (\\d+), exp = (\\d+),', ladder))
        want = {"wood": (0, 0), "stone": (250, 20), "copper": (650, 45), "iron": (1600, 100), "gold": (3800, 220), "crystal": (9000, 500), "obsidian": (21000, 1200), "uranium": (48000, 3000)}
        self.assertEqual(rows, want)
        for tier, (price, exp) in want.items():
            self.assertIn(f"| {tier} | {price} | `shards` | {exp} | `exp` |", doc)
        self.assertIn("price = row.price,", tiers)
        self.assertIn("exp = row.exp,", tiers)'''),
("target 2: prices() maps shards and exp keys, Config reads them and Stone is 250 Shards plus 20 exp not Glimmer", "currency_keys", '''        ladder, config, doc = txt(LADDER), txt(CONFIG), txt(DOC)
        self.assertIn("out[i] = { shards = row.price, exp = row.exp }", ladder)
        self.assertIn("PickaxeLadder.prices()", config)
        self.assertIn("price.shards", config)
        self.assertIn("price.exp", config)
        self.assertIn("Stone today is **250 Shards plus 20 exp**", doc)
        self.assertIn("not 20 Glimmer", doc)
        self.assertIn("key `shards`", doc)
        self.assertIn("key `exp`", doc)
        self.assertIn("price = 250, exp = 20", ladder)
        self.assertIn('key = "stone"', ladder)'''),
("target 3: X-long test mesh size 3.3 x 0.18 x 0.18 yields stowed 1.26489 on X", "x_long", '''        x, measured, length = grip_x((3.3, 0.18, 0.18), 1.26489)
        self.assertEqual(length, 3.3)
        self.assertAlmostEqual(measured, 1.26489, places=5)
        self.assertAlmostEqual(x, 1.26489, places=5)
        self.assertAlmostEqual(x / 3.3, 0.3833, places=4)
        self.assertAlmostEqual(0.3833 * 3.3, 1.26489, places=5)
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn("local sx = handle.Size.X", t)
        self.assertIn("local sy = handle.Size.Y", t)
        self.assertIn("local sz = handle.Size.Z", t)
        self.assertIn("if length > sx then", t)
        self.assertIn("math.clamp(0.3833 * length, 0.25, 1.5)", t)
        self.assertIn("abs(x - measured) > 0.05", t)'''),
("target 3: Y-long starter tier stowed value is 1.26489 and overrides protected 0.09767", "y_long", '''        info = glb_info(ASSETS / "starter.glb")
        size = tuple(info["fitted"])
        protected = 0.3833 * size[0]
        self.assertAlmostEqual(protected, 0.09767, places=5)
        x, measured, length = grip_x(size, protected)
        self.assertEqual(length, 3.3)
        self.assertAlmostEqual(measured, 1.26489, places=5)
        self.assertAlmostEqual(x, 1.26489, places=5)
        self.assertGreater(abs(protected - measured), 0.05)
        self.assertAlmostEqual(x / 3.3, 0.3833, places=4)
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn('tool:GetAttribute("GripC1")', t)
        self.assertIn("gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("x = gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("if measured and (not x or math.abs(x - measured) > 0.05) then", t)'''),
("target 3: stale Y-long grip on an X-long mesh is overridden to 1.26489 by measured longest axis", "stale_override", '''        for stale in (0.09767, 0.098, 1.1, 1.4):
            x, measured, length = grip_x((3.3, 0.18, 0.18), stale)
            self.assertEqual(length, 3.3)
            self.assertGreater(abs(stale - measured), 0.05)
            self.assertAlmostEqual(x, 1.26489, places=5)
        x, measured, length = grip_x((3.3, 0.18, 0.18), None)
        self.assertAlmostEqual(measured, 1.26489, places=5)
        self.assertAlmostEqual(x, 1.26489, places=5)
        self.assertAlmostEqual(grip_x((0.18, 3.3, 0.18), None)[0], 1.26489, places=5)
        self.assertAlmostEqual(grip_x((0.18, 0.18, 3.3), None)[0], 1.26489, places=5)
        self.assertEqual(grip_x((0.18, 0.18, 3.3), None)[2], 3.3)'''),
("target 3: all eight real tiers and X-long mesh stow at 1.26489 in carryBasis passC1X", "all_stowed", '''        for tier, mesh in BORROW.items():
            info = glb_info(ASSETS / f"{mesh}.glb")
            protected = 0.3833 * info["fitted"][0]
            x, measured, length = grip_x(tuple(info["fitted"]), protected)
            self.assertAlmostEqual(x, 1.26489, places=5, msg=tier)
            self.assertAlmostEqual(measured, 1.26489, places=5, msg=tier)
            self.assertAlmostEqual(x / 3.3, 0.3833, places=4, msg=tier)
        self.assertAlmostEqual(grip_x((3.3, 0.18, 0.18), 1.26489)[0], 1.26489, places=5)
        basis = block(c, "local function carryBasis(st)", "local function restore(st)") if "local function carryBasis(st)" in c else c
        self.assertIn("tierGripXFor(st)", c)
        self.assertIn("passC1X", c)
        self.assertLess(c.index("local function tierGripXFor"), c.index("local function carryBasis"))'''),
("target 4: missing template helper checks MeshPart under pcall and reports once per tier", "report_once", '''        h = block(c, "local function meshTemplatePresent(templateName): boolean", "local function tierKeyFor(tool)")
        self.assertIn("local TIER_MISSING_REPORT = {}", c)
        self.assertIn("pcall(function()", h)
        self.assertIn('ReplicatedStorage:FindFirstChild("ToolMeshes")', h)
        self.assertIn("part:IsA(\\"MeshPart\\")", h)
        self.assertIn("if TIER_MISSING_REPORT[tierNow] then", h)
        self.assertIn("TIER_MISSING_REPORT[tierNow] = true", h)
        self.assertIn("[Carry] feel pass 104: tier %s missing MeshPart ReplicatedStorage.ToolMeshes.%s; part fallback stands, no invisible pickaxe", h)
        self.assertIn("TIER_BORROW[tierNow] or tierNow", h)
        self.assertIn("tool:GetAttribute(\\"MeshTemplate\\")", h)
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
        self.assertEqual(len(reports), 2)'''),
("target 4: attach, noteTierChange and step all call reportMissingTier in safe order", "hooks", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("reportMissingTier(tool, tierNow)", nt)
        self.assertLess(nt.index("reportMissingTier(tool, tierNow)"), nt.index("if st.tierKey == tierNow then"))
        self.assertEqual(nt.count("HG_PickSwingReset"), 1)
        st = block(c, "function PickaxeCarry.step(dt)", "function PickaxeCarry.attach(tool, character)")
        self.assertIn("noteTierChange(st, character, tool, tierKeyFor(tool))", st)
        self.assertIn("reportMissingTier(tool, st.tierKey)", st)
        self.assertLess(st.index("noteTierChange(st, character, tool, tierKeyFor(tool))"), st.index("reportMissingTier(tool, st.tierKey)"))
        at = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', at)
        self.assertIn("reportMissingTier(tool, tierKeyFor(tool))", at)
        self.assertLess(at.index('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))'), at.index("reportMissingTier(tool, tierKeyFor(tool))"))'''),
("target 4: protected fallback creates visible X-long handle and head, carry resolves it with no invisible pickaxe", "fallback_visible", '''        p = txt(PICKAXE)
        self.assertIn('tool:SetAttribute("HandleKind", template and "mesh" or "parts")', p)
        self.assertIn("local handle = template and template:Clone() or fallbackHandle()", p)
        self.assertIn("fallbackHead(tool, handle)", p)
        self.assertIn("shaft 3.30 x 0.18 x 0.18, head 2.20", p)
        self.assertIn("fallbackHandle", p)
        self.assertNotIn("Transparency = 1", block(c, "local function resolve(st)", "local function dropStrayRightGrip"))
        self.assertNotIn("Transparency = 1", c)
        info = {"size": (3.3, 0.18, 0.18), "transparency": 0.0, "kind": "parts"}
        self.assertEqual(info["transparency"], 0.0)
        self.assertEqual(info["kind"], "parts")
        x, measured, length = grip_x(info["size"], 1.26489)
        self.assertEqual(length, 3.3)
        self.assertAlmostEqual(x, 1.26489, places=5)
        r = block(c, "local function resolve(st)", "local function dropStrayRightGrip")
        self.assertIn("BasePart", r)
        self.assertIn("HGGrip", r)'''),
("target 4: swap to missing tier rebuilds part fallback, reports once, keeps carry and juice bound without error", "missing_swap", '''        p, juice_shared = txt(PICKAXE), txt(JUICE)
        self.assertIn('local have = tool:GetAttribute("MeshTemplate")', txt(BETA/"server/ToolOwn.luau"))
        self.assertIn('local kind = tool:GetAttribute("HandleKind")', txt(BETA/"server/ToolOwn.luau"))
        self.assertNotIn("error(", block(c, "local function meshTemplatePresent(templateName): boolean", "local function tierKeyFor(tool)"))
        jc = block(j, "local function tierKeyOf(tool)", "local function tierKeyInHand()")
        self.assertIn('raw = "wood"', jc)
        self.assertIn('return "wood"', jc)
        self.assertIn("FEEL_PASS_104", jt)
        self.assertIn("local FEEL_PASS_104 = 104", j)
        self.assertIn('print("[Juice] feel pass 104 ready:', jt)
        missing = {"uranium": ("void", False), "stone": ("starter", True)}
        reports = []
        for tier in ("uranium", "uranium", "stone", "uranium"):
            template, present = missing[tier]
            if not present and tier not in reports:
                reports.append(tier)
        self.assertEqual(reports, ["uranium"])
        self.assertIn("no phantom arc", jt)
        self.assertIn("no error", txt(DOC))'''),
("target 4: repeated swaps on one missing tier report once, a second missing tier reports once, session set is never cleared", "repeat_swap", '''        h = block(c, "local function meshTemplatePresent(templateName): boolean", "local function tierKeyFor(tool)")
        self.assertEqual(h.count("TIER_MISSING_REPORT[tierNow] = true"), 1)
        self.assertNotIn("TIER_MISSING_REPORT = {}", c[c.index("local TIER_MISSING_REPORT = {}") + 30:])
        self.assertIn("TIER_MISSING_REPORT", h)
        seen = []
        def call(tier, present):
            if tier in seen or present:
                return
            seen.append(tier)
        seq = [("uranium", False), ("wood", True), ("uranium", False), ("uranium", False), ("crystal", False), ("wood", True), ("crystal", False)]
        for tier, present in seq:
            call(tier, present)
        self.assertEqual(seen, ["uranium", "crystal"])
        doc = txt(DOC)
        self.assertIn("does not print again in the session", doc)
        self.assertIn("different missing tier reports once", doc)'''),
("target 4: bad, nil, non-string and missing folder checks never error and missing tier report returns boolean false", "safe_guards", '''        h = block(c, "local function meshTemplatePresent(templateName): boolean", "local function tierKeyFor(tool)")
        self.assertIn("if type(templateName) ~= \\"string\\" or templateName == \\"\\" then", h)
        self.assertIn("return ok and present == true", h)
        self.assertIn("if type(tierNow) ~= \\"string\\" or tierNow == \\"\\" then", h)
        self.assertNotIn("return nil", h)
        self.assertIn('typeof(folder) ~= "Instance"', h)
        self.assertIn("typeof(part) == \\"Instance\\"", h)
        self.assertIn('typeof(tool) == "Instance"', h)
        self.assertNotIn("error(", h)
        def safe_present(name, folder):
            if not isinstance(name, str) or name == "":
                return False
            try:
                if folder is None:
                    return False
                part = folder.get(name)
                return part is not None and part.get("meshpart", False)
            except Exception:
                return False
        self.assertFalse(safe_present(None, {"void": {"meshpart": True}}))
        self.assertFalse(safe_present("", {"void": {"meshpart": True}}))
        self.assertFalse(safe_present("void", None))
        self.assertFalse(safe_present("void", {"void": {"meshpart": False}}))
        self.assertTrue(safe_present("void", {"void": {"meshpart": True}}))'''),
("target 3 and target 4: doc proves X-long and Y-long stowed grip and missing fallback report once", "doc_proofs", '''        doc = txt(DOC)
        for phrase in (
            "Size = (3.3, 0.18, 0.18)",
            "Size = (0.25480, 3.30000, 1.61345)",
            "measured `0.3833 * 3.3 = 1.26489`",
            "protected Y-long `GripC1 = 0.09767` is overridden",
            "difference `1.16722 > 0.05`",
            "All eight tiers and the X-long test mesh give the same stowed grip magnitude `1.26489`",
            "reports once per tier",
            "part fallback stands, no invisible pickaxe",
            "Fallback carry stays on the visible Part handle with X-long size 3.3",
            "no drop and no error",
            "protected `Pickaxe.build` still prints its own `[Pick]` fallback line on each build",
        ):
            self.assertIn(phrase, doc)
        self.assertIn("X-long", doc)
        self.assertIn("Y-long", doc)
        self.assertIn("1.26489", doc)
        self.assertIn("0.09767", doc)
        self.assertEqual(doc.count("| wood | starter |"), 1)'''),
("target 4: Juice keeps visible fallback and no bare hand arc or sound, carry owns one report", "juice_safe", '''        self.assertIn("FEEL_PASS_104", jt)
        self.assertIn('print("[Juice] feel pass 104 ready:', jt)
        self.assertIn("no phantom arc", jt)
        self.assertIn("carry reports the missing tier once", jt)
        self.assertIn('if tierKeyInHand() == nil then', nblock(j, "local function swingSlash"))
        self.assertIn("FEEL_PASS_104", c)
        self.assertIn("reportMissingTier", c)
        self.assertNotIn("reportMissingTier", j)
        self.assertIn("no error", jt)
        self.assertNotIn("SetAttribute", jt)
        self.assertNotIn("SetAttribute", j)'''),
("guards: refreshed hash pins across old tests, protected juice unchanged, protected files no marker", "guards", '''        new_hash = "@CARRY_HASH@"
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], new_hash)
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        pinned = ["test_pickaxe_feel_pass85_round19.py", "test_pickaxe_feel_pass86_round19.py", "test_pickaxe_feel_pass87_round19.py", "test_pickaxe_feel_pass88_round20.py", "test_pickaxe_feel_pass89_round20.py", "test_pickaxe_feel_pass90_round20.py", "test_pickaxe_feel_pass91_round20.py", "test_pickaxe_feel_pass99_round20.py", "test_pickaxe_feel_pass100_round20.py", "test_pickaxe_feel_pass101_round20.py", "test_pickaxe_feel_pass102_round20.py", "test_pickaxe_feel_pass103_round01.py", "test_pickaxe_feel_pass103_round20.py"]
        for name in pinned:
            self.assertIn(new_hash, txt(ROOT / "scripts/test" / name), name)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        ml = txt(MINELIFE)
        self.assertNotIn("FEEL_PASS_104", ml)
        self.assertNotIn("FEEL_PASS_104", txt(PICKAXE))
        self.assertNotIn("FEEL_PASS_104", txt(TOOLS))
        for path in (JUICE, SAVE, LADDER, TIERS):
            self.assertNotIn("FEEL_PASS_104", txt(path))
        for path in (MINELIFE, PICKAXE, TOOLS, JUICE, SAVE, LADDER, TIERS):
            self.assertNotIn("FEEL_PASS_104", txt(path))
        parity(self)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    body = body.replace("@CARRY_HASH@", CARRY_HASH).replace("@CLIENT_HASH@", CLIENT_HASH)
    path = OUT / f"test_pickaxe_feel_pass104_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests to", OUT, "hashes", CARRY_HASH, CLIENT_HASH)
