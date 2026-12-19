"""Pass 98 generator: 20 fail-first checks for tier swap sound, hit beat and origin parity report."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 98 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS98.md"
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
class PickaxeFeelPass98Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_98", ct)
        self.assertIn("FEEL_PASS_98", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("carry pass 98 marker and ready print follow pass 97", "carry_marker", '''        self.assertIn("PickaxeCarry.FEEL_PASS_98 = 98", c)
        self.assertLess(c.index("FEEL_PASS_97 = 97"), c.index("FEEL_PASS_98 = 98"))
        self.assertLess(c.index("FEEL_PASS_98 = 98"), c.index('print("[Carry] feel pass 98 ready:'))
        self.assertIn("tier swap while held", ct)'''),
("juice pass 98 marker and ready print follow pass 97", "juice_marker", '''        self.assertIn("local FEEL_PASS_98 = 98", j)
        self.assertLess(j.index("FEEL_PASS_97 = 97"), j.index("FEEL_PASS_98 = 98"))
        self.assertIn('print("[Juice] feel pass 98 ready:', jt)
        self.assertIn("higher and lower tier swaps while held", jt)'''),
("carry noteTierChange writes new tier and one swing reset clears old lean", "carry_note", '''        h = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierNow)', h)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', h)
        self.assertEqual(h.count("HG_PickSwingReset"), 1)
        self.assertIn("st.wasSwinging = false", h)
        self.assertIn("st.drop = 0", h)
        self.assertIn("st.swingLean = 0", h)
        self.assertIn("st.swingLift = 0", h)
        self.assertIn("return true", h)'''),
("carry step checks tier change before pose and initializes tierKey in attach", "carry_step", '''        s = block(c, "function PickaxeCarry.step(dt)", "HG_PickCarryPhone")
        self.assertIn("noteTierChange(st, character, tool, tierKeyFor(tool))", s)
        self.assertLess(s.index("noteTierChange"), s.index("local joint = resolve(st)"))
        self.assertIn("tierKey = tierKeyFor(tool)", nblock(c, "function PickaxeCarry.attach(tool, character)"))
        self.assertIn("local FEEL_PASS_98 = 98", c)'''),
("carry same tool attach detects in place tier change before ensureBound", "carry_attach", '''        a = block(c, "if state.tool == tool and state.character == character then", "return state")
        self.assertIn("noteTierChange(state, character, tool, tierKeyFor(tool))", a)
        self.assertIn("Pickaxe feel pass 98", ct)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', nblock(c, "local function noteTierChange"))'''),
("carry swap writes reset once and no old carry swing or lean survives", "carry_reset", '''        h = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertEqual(h.count("HG_PickSwingReset"), 1)
        self.assertIn("st.wasSwinging = false", h)
        self.assertIn("st.returnHold = 0", h)
        self.assertIn("st.lastBack = nil", h)
        self.assertNotIn("swingSlash", h)
        self.assertIn("Pickaxe feel pass 98", ct)'''),
("juice applyTierNow clears arc timing and bumps tier epoch once", "juice_apply", '''        a = nblock(j, "local function applyTierNow")
        for line in ("state.tierEpoch = (state.tierEpoch or 0) + 1", "state.nextSlash = 0", "state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "state.lastComboPhase = nil", "state.impactTier = nil", "clearLook()"):
            self.assertIn(line, a)
        self.assertIn("not force and state.tierKey == key", a)
        self.assertIn("Pickaxe feel pass 98", jt)'''),
("juice syncTierNow reads tier in hand and swingSlash syncs before arc start", "juice_sync", '''        s = nblock(j, "local function syncTierNow")
        self.assertIn("tierKeyInHand()", s)
        self.assertIn("applyTierNow(key)", s)
        sl = block(j, "local function swingSlash()", "local handle = typeof(state.tool)")
        self.assertIn("syncTierNow()", sl)
        self.assertIn("Pickaxe feel pass 98", jt)'''),
("juice watches tool Tier attribute and applies a swap at once", "juice_watch", '''        w = nblock(j, "local function watchTier")
        self.assertIn('GetAttributeChangedSignal("Tier")', w)
        self.assertIn("state.tool == tool", w)
        self.assertIn("tierKeyOf(tool)", w)
        self.assertIn("applyTierNow(keyNow)", w)
        wd = nblock(j, "local function watchDestroy")
        self.assertIn("watchTier(tool)", wd)
        self.assertIn("Pickaxe feel pass 98", jt)'''),
("onImpact syncs tier on swap frame before hit beat and records impact tier", "impact_sync", '''        imp = block(j, "local function onImpact", "local hitSeam = seamNear(at)")
        self.assertIn("local equippedKey = syncTierNow()", imp)
        self.assertLess(imp.index("syncTierNow()"), imp.index("local hitFrame = swingFrameNow"))
        self.assertIn("state.impactTier = equippedKey or state.tierKey", imp)
        self.assertIn("Pickaxe feel pass 98", jt)'''),
("hit beat and arc colour use equipped tier glow over old server hitColour", "impact_tier_colour", '''        imp = block(j, "local function onImpact", "local hitSeam = seamNear(at)")
        self.assertIn("local colour = profileNow().glow", imp)
        self.assertIn("if equippedKey == nil and typeof(hitColour) == \\"Color3\\"", imp)
        self.assertIn("colour = hitColour", imp)
        self.assertIn("state.impactTier = equippedKey or state.tierKey", imp)
        self.assertIn("Pickaxe feel pass 98", jt)'''),
("hit sound locks tier key epoch and pitch and aborts delayed old tier sounds", "sound_lock", '''        h = nblock(j, "local function hitSound")
        self.assertIn("local soundTierKey = syncTierNow() or state.tierKey", h)
        self.assertIn("local soundTierEpoch = state.tierEpoch or 0", h)
        self.assertIn("local soundTierPitch = tierPitchFor(soundTierKey)", h)
        self.assertIn("* soundTierPitch", h)
        self.assertEqual(h.count("tierKeyInHand() ~= soundTierKey"), 3)
        self.assertIn("Pickaxe feel pass 98", jt)'''),
("break sound knock and layer and tail all use locked tier pitch", "break_sound", '''        h = nblock(j, "local function hitSound")
        self.assertIn("layerPitch = layerPitch * soundTierPitch", h)
        self.assertIn("tailPitch = tailPitch * soundTierPitch", h)
        self.assertIn("breakPitch = breakPitch * soundTierPitch", h)
        self.assertIn("layer.PlaybackSpeed = soundPitch(Juice.pitch() * layerPitch)", h)
        self.assertIn("tail.PlaybackSpeed = soundPitch(Juice.pitch() * tailPitch)", h)
        self.assertIn("knock.PlaybackSpeed = soundPitch(Juice.pitch() * breakPitch)", h)
        self.assertEqual(h.count("(state.tierEpoch or 0) ~= soundTierEpoch"), 3)
        tp = nblock(j, "local function tierPitchFor")
        self.assertIn("row.trailWidth", tp)
        self.assertIn("0.96", tp)
        self.assertIn("1.08", tp)'''),
("juice bindTool keeps clearLook and pass97 timing reset while applying new tier", "bind_swap", '''        bt = nblock(j, "local function bindTool")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bt)
        self.assertIn("clearLook()", bt)
        self.assertIn("local tierNow = tierKeyOf(tool)", bt)
        self.assertIn("applyTierNow(tierNow, toolChanged)", bt)
        self.assertIn("state.tool = tool", bt)
        self.assertIn("state.swingSlashDone = false", bt)
        self.assertIn("state.lastArcWall = nil", bt)
        self.assertIn("state.tierKey = tierKeyOf(tool)", bt)
        self.assertLess(bt.index("applyTierNow(tierNow, toolChanged)"), bt.index("state.tool = tool"))'''),
("release tool bumps tier epoch and clears impact tier lock", "release_tier", '''        r = nblock(j, "local function releaseTool")
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", r)
        self.assertIn("state.impactTier = nil", r)
        self.assertIn("state.tierKey = nil", r)
        self.assertIn("state.tool = nil", r)
        self.assertIn("clearLook()", r)'''),
("swing reset signal bumps tier epoch and drops impact tier lock", "reset_tier", '''        r = block(j, 'character:GetAttributeChangedSignal("HG_PickSwingReset")', 'GetAttributeChangedSignal("HG_SwingFrameNow")')
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", r)
        self.assertIn("state.impactTier = nil", r)
        self.assertIn("state.lastArcWall = nil", r)
        self.assertIn("clearLook()", r)
        self.assertIn("(state.tierEpoch or 0) ~= soundTierEpoch", nblock(j, "local function hitSound"))'''),
("higher tier swap keeps exact new tier key and pitch and clears old look", "higher_swap", '''        h = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierNow)', h)
        p = nblock(j, "local function profileNow")
        self.assertIn("tierKeyInHand()", p)
        self.assertIn("Juice.PROFILES[key]", p)
        self.assertNotIn('or "wood"', p[p.index("if key then"):p.index("return Juice.profile")])
        self.assertIn("applyTierNow(tierNow, toolChanged)", nblock(j, "local function bindTool"))
        self.assertIn("Pickaxe feel pass 98", jt)'''),
("lower tier swap clears old arc and report lists 37 parity files and commits", "lower_report", '''        a = nblock(j, "local function applyTierNow")
        self.assertIn("state.lastArcWall = nil", a)
        self.assertIn("clearLook()", a)
        self.assertIn("higher and lower tier swaps while held", jt)
        self.assertIn("Every file whose BETA and map copies now differ (37)", doc)
        self.assertIn("cd93ddcee", doc)
        self.assertIn("8f0f137a2", doc)
        self.assertIn("Already differed before `1c84d455c`", doc)'''),
("two quick swings across swap reset arc timing before each swing and report constants", "two_swings", '''        f = block(j, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn("state.lastArcWall = nil", f)
        self.assertLess(f.index("state.lastArcWall = nil"), f.index("swingSlash()"))
        ph = block(j, 'character:GetAttributeChangedSignal("HG_ComboPhase")', 'UserInputService.TouchStarted')
        self.assertIn("state.lastArcWall = nil", ph)
        self.assertLess(ph.index("state.lastArcWall = nil"), ph.index("swingSlash()"))
        self.assertIn("state.lastArcWall = os.clock()", nblock(j, "local function swingSlash"))
        self.assertIn("Enum.RenderPriority.Character.Value + 10", doc)
        self.assertIn("Enum.RenderPriority.Character.Value + 16", doc)
        self.assertIn("glimmer", doc)
        self.assertIn("exp", doc)'''),
("guards lane only no juice SetAttribute and protected files clean", "guards", '''        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertIn('SetAttribute("HG_PickSwingReset"', nblock(c, "local function noteTierChange"))
        self.assertNotIn("Right Shoulder.Transform", c)
        self.assertNotIn("FEEL_PASS_98", txt(BETA/"server/PhysicalMining.luau"))
        self.assertNotIn("FEEL_PASS_98", txt(BETA/"shared/PickaxeSwing.luau"))
        self.assertNotIn("FEEL_PASS_98", txt(BETA/"server/Save.luau"))
        self.assertIn("Part A", doc)
        self.assertIn("Part B", doc)'''),
]
assert len(tests)==20, len(tests)
for i,(title,slug,body) in enumerate(tests,1):
    (OUT / f"test_pickaxe_feel_pass98_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
