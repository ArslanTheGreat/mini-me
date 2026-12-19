from pathlib import Path
ROOT=Path('.')
HEAD='''"""Pickaxe feel pass 91 round {n:02d}: {title} (TEST ONLY)."""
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
    return "\\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class Pass91Round{n:02d}(unittest.TestCase):
    def test_round_{n:02d}(self):
{bodies}
if __name__ == "__main__":
    unittest.main()
'''
B={
1:'''        c = code(CLIENT)
        tbl = fn(c, "local PHONE_LAYOUT = {", "local FEEL_PASS_84")
        for key in ("viewMin = 480", "viewMax = 900", "numberMin = 32", "arcRadiusMin = 1.8", "arcThicknessMin = 0.20", "flashTransparencyMin = 0.62", "tintBrightnessMax = 0.04", "tintContrastMax = 0.20", "barWidthMax = 0.62", "barHeightMin = 0.012"):
            self.assertIn(key, tbl)
        for key in ("viewMin", "viewMax", "numberMin", "arcRadiusMin", "arcThicknessMin", "flashTransparencyMin", "tintBrightnessMax", "tintContrastMax", "barWidthMax", "barHeightMin"):
            self.assertGreaterEqual(len(re.findall(r"PHONE_LAYOUT\\." + key + r"\\b", c)), 1, key)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
2:'''        c = code(CLIENT)
        sl = fn(c, "local function slash", "local function sparks")
        block = sl[sl.index("if phoneNow() then"):sl.index("local span = math.rad(slashSpanDeg)")]
        self.assertIn("slashRadius = math.max(slashRadius, PHONE_LAYOUT.arcRadiusMin)", block)
        self.assertIn("slashThickness = math.max(slashThickness, PHONE_LAYOUT.arcThicknessMin)", block)
        self.assertNotIn("1.8)", block)
        self.assertNotIn("0.20)", block)
        self.assertIn("PHONE_LAYOUT = {", c)''',
3:'''        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        block = imp[imp.index("if onPhone then"):imp.index("local warm =")]
        for s in ("PHONE_LAYOUT.flashTransparencyMin", "PHONE_LAYOUT.tintBrightnessMax", "PHONE_LAYOUT.tintContrastMax"):
            self.assertIn(s, block)
        for s in ("0.62)", "0.04)", "0.20)"):
            self.assertNotIn(s, block)
        self.assertIn("flashTransparencyMin = 0.62", c)''',
4:'''        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        block = imp[imp.index("if onPhone then\\n\\t\\t\\tbarWidth"):imp.index("local barSeconds")]
        self.assertIn("barWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)", block)
        self.assertIn("barHeight = math.max(barHeight, PHONE_LAYOUT.barHeightMin)", block)
        self.assertNotIn("0.62)", block)
        self.assertNotIn("0.012)", block)
        self.assertIn("barWidthMax = 0.62", c)''',
5:'''        c = code(CLIENT)
        h = fn(c, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn("math.min(width, height) <= PHONE_LAYOUT.viewMin", h)
        self.assertIn("width <= PHONE_LAYOUT.viewMax and height <= PHONE_LAYOUT.viewMax", h)
        self.assertNotIn("<= 480", h)
        self.assertNotIn("<= 900", h)
        self.assertIn("viewMin = 480", c)''',
6:'''        r = raw(CLIENT)
        self.assertIn("-- Pickaxe feel pass 83: a phone needs touch input and a phone-sized viewport; a missing camera reads as a phone only on touch.", r)
        self.assertNotIn("a phone is a touch device or a small viewport", r)
        c = code(CLIENT)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
7:'''        r = raw(CARRY)
        self.assertIn("-- Pickaxe feel pass 83: a phone needs touch input and a phone-sized viewport; a missing camera reads as a phone only on touch.", r)
        self.assertNotIn("a phone is a touch device or a small viewport", r)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_91 = 91", c)''',
8:'''        c = code(CLIENT)
        self.assertNotIn("state.impactSlot", c)
        self.assertNotIn("impactSlot =", c)
        self.assertNotIn("impactSlot = 1,", c)
        self.assertIn("seamStageCue.slot = slotNow", c)
        self.assertIn("seamStageCue.slot = 1", c)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
9:'''        c = code(CLIENT)
        self.assertNotIn("state.slashFrame", c)
        self.assertNotIn("slashFrame = nil,", c)
        self.assertIn("state.swingSlashDone = true", c)
        self.assertIn('runFx("slash", slash, at, profileNow().glow)', c)
        self.assertNotIn("state.slashFrame = swingFrameNow(state.character)", c)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
10:'''        c = code(CLIENT)
        self.assertNotIn("state.impactFrame", c)
        self.assertNotIn("impactFrame = nil,", c)
        self.assertIn("local hitFrame = swingFrameNow(character)", c)
        self.assertIn("state.impactStage = stageNow", c)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
11:'''        c = code(CLIENT)
        f = fn(c, "local function slash(at: Vector3, colour: Color3)", "local function sparks(at: Vector3, colour: Color3)")
        self.assertIn("stage = swingStageNow(character, 1)", f)
        self.assertNotIn("rawStage", f)
        self.assertNotIn("math.clamp(math.floor(stage), 1, 3)", f)
        self.assertIn("local function swingStageNow", c)''',
12:'''        c = code(CLIENT)
        f = fn(c, "local function sparks(at: Vector3, colour: Color3)", "local function impactFrameFlash")
        self.assertIn("local stage = swingStageNow(stageChar, 1)", f)
        self.assertNotIn("rawStage", f)
        self.assertNotIn("math.clamp(math.floor(stage), 1, 3)", f)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
13:'''        c = code(CLIENT)
        f = fn(c, "local function impactFrameFlash", "local function shake")
        self.assertIn("local stage = swingStageNow(state.character, 1)", f)
        self.assertNotIn("rawStage", f)
        self.assertNotIn("math.clamp(math.floor(stage), 1, 3)", f)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
14:'''        c = code(CLIENT)
        f = fn(c, "local function pickaxeHeadPoint()", "local function swingSlash()")
        self.assertIn("local stage = swingStageNow(character, 1)", f)
        self.assertNotIn("rawStage", f)
        self.assertNotIn("math.clamp(math.floor(rawStage), 1, 3)", f)
        self.assertIn("local FEEL_PASS_91 = 91", c)''',
15:'''        r = raw(CARRY)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_91 = 91", c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_90 = 90"), c.index("PickaxeCarry.FEEL_PASS_91 = 91"))
        lines = [l for l in r.splitlines() if "[Carry] feel pass 91 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(r.index("[Carry] feel pass 90 ready:"), r.index("[Carry] feel pass 91 ready:"))
        self.assertIn("clean-up pass", lines[0])''',
16:'''        r = raw(CLIENT)
        c = code(CLIENT)
        self.assertIn("local FEEL_PASS_91 = 91", c)
        self.assertLess(c.index("local FEEL_PASS_90 = 90"), c.index("local FEEL_PASS_91 = 91"))
        lines = [l for l in r.splitlines() if "[Juice] feel pass 91 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(r.index("[Juice] feel pass 90 ready:"), r.index("[Juice] feel pass 91 ready:"))
        self.assertIn("clean-up pass", lines[0])''',
17:'''        carry = code(CARRY)
        client = code(CLIENT)
        for name, text in (("Carry", carry), ("Client", client)):
            defs = re.findall(r"(?:local\\s+)?function\\s+([A-Za-z0-9_.:]+)\\s*\\(", text)
            self.assertTrue(defs, name)
            for full in defs:
                base = full.split(".")[-1].split(":")[-1]
                uses = len(re.findall(r"(?<![A-Za-z0-9_])" + re.escape(base) + r"\\b", text))
                self.assertGreaterEqual(uses, 2, name + " helper not called: " + full)
        self.assertIn("PickaxeCarry.FEEL_PASS_91 = 91", carry)
        self.assertIn("local FEEL_PASS_91 = 91", client)''',
18:'''        writers = set()
        for p in BETA.rglob("*.luau"):
            writers.update(re.findall(r':SetAttribute\\(\\s*"([^"]+)"', raw(p)))
        for f in (CARRY, CLIENT):
            t = code(f)
            reads = set(re.findall(r':GetAttribute\\(\\s*"([^"]+)"', t))
            self.assertTrue(reads, f.name)
            for name in sorted(reads):
                self.assertIn(name, writers, f.name + " reads attribute with no writer: " + name)
        self.assertIn("PickaxeCarry.FEEL_PASS_91 = 91", code(CARRY))
        self.assertIn("local FEEL_PASS_91 = 91", code(CLIENT))''',
19:'''        c = code(CLIENT)
        self.assertNotIn("local rawStage", c)
        self.assertNotIn("type(rawStage) ~= \\"number\\"", c)
        self.assertNotIn("state.impactSlot", c)
        self.assertNotIn("state.slashFrame", c)
        self.assertNotIn("state.impactFrame", c)
        self.assertIn("stage = swingStageNow(character, 1)", c)
        self.assertIn("local stage = swingStageNow(stageChar, 1)", c)
        self.assertIn("local stage = swingStageNow(state.character, 1)", c)
        for key in ("numberMin", "arcRadiusMin", "arcThicknessMin", "flashTransparencyMin", "tintBrightnessMax", "tintContrastMax", "barWidthMax", "barHeightMin", "viewMin", "viewMax"):
            self.assertIn("PHONE_LAYOUT." + key, c)''',
20:'''        parity(self)
        c = code(CLIENT)
        cc = code(CARRY)
        self.assertNotIn("SetAttribute", c)
        self.assertNotIn("R15", c)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", cc)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "a050fbad9d7bf32e")
        self.assertIn('PickaxeCarry.FEEL_PASS_91 = 91', cc)
        self.assertIn('local FEEL_PASS_91 = 91', c)
        self.assertIn('[Carry] feel pass 91 ready:', raw(CARRY))
        self.assertIn('[Juice] feel pass 91 ready:', raw(CLIENT))''',
}
titles={1:'phone layout table fields all live',2:'slash uses phone layout arc floors',3:'flash uses phone layout caps',4:'bar uses phone layout caps',5:'client phone limits use layout table',6:'client phone comment matches pass 83 rule',7:'carry phone comment matches pass 83 rule',8:'dead impactSlot field removed',9:'dead slashFrame field removed',10:'dead impactFrame field removed',11:'slash stage reader single helper',12:'sparks stage reader single helper',13:'impact frame stage reader single helper',14:'head point stage reader single helper',15:'carry pass 91 marker and ready print',16:'juice pass 91 marker and ready print',17:'all helpers are called',18:'all attribute reads have writers',19:'dead code absent across both files',20:'pass 91 scope parity and protected files'}
for n,body in B.items():
    (ROOT/'scripts/test'/f'test_pickaxe_feel_pass91_round{n:02d}.py').write_text(HEAD.format(n=n,title=titles[n],bodies=body))
print('wrote',len(B))
