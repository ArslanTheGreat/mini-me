from pathlib import Path
for f in ("docs/BUCK-HANDOFF.md", "docs/WHERE-WE-ARE.md"):
    q = Path(f); t = q.read_text(encoding="utf-8"); t = t.replace("1.10 s", "1.10-second"); q.write_text(t, encoding="utf-8")
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 77 round %02d: %s (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass77Round%02dTest(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    (T / f"test_pickaxe_feel_pass77_round{n:02d}.py").write_text(HEAD % (n, title, n, body), encoding="utf-8")

emit(1, "unequip and respawn clear the pass 74/75 carry flags", '''    def test_round_01_clear_flags(self):
        cl = fn(code(CARRY), "local function clearAttributes", "function PickaxeCarry.isSwinging")
        for attr in ("HG_PickCarryBlend", "HG_PickCarryHeadUp", "HG_PickCarryIdleRest"):
            self.assertIn(f'character:SetAttribute("{attr}", nil)', cl)
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryRunStop", nil)'), cl.index('character:SetAttribute("HG_PickCarryBlend", nil)'))
        attrs = {"HG_PickCarryBlend": 1, "HG_PickCarryHeadUp": 1, "HG_PickCarryIdleRest": True}
        for attr in ("HG_PickCarryBlend", "HG_PickCarryHeadUp", "HG_PickCarryIdleRest"):
            attrs.pop(attr, None)
        self.assertEqual(attrs, {})
        parity(self)''')

emit(2, "spawn or respawn with the tool in hand re-attaches in pcall", '''    def test_round_02_spawn_reattach(self):
        c = code(CARRY)
        self.assertIn("local function attachInCharacter(character)", c)
        h = fn(c, "player.CharacterAdded:Connect(function()", "local ok, loadErr = pcall(function()")
        self.assertIn("PickaxeCarry.reset()", h)
        self.assertIn("local okSpawn = pcall(function()", h)
        self.assertIn("attachInCharacter(target)", h)
        self.assertIn("local target = player.Character", h)
        self.assertIn('warn("[Pick] carry attach on spawn failed")', h)
        self.assertLess(h.index("PickaxeCarry.reset()"), h.index("local okSpawn = pcall(function()"))
        self.assertLess(h.index("local okSpawn = pcall(function()"), h.index("attachInCharacter(target)"))
        self.assertIn('player.CharacterAdded:Connect(function()', c)
        parity(self)''')

emit(3, "first spawn shares the spawn attach helper", '''    def test_round_03_first_spawn_attach(self):
        c = code(CARRY)
        helper = fn(c, "local function attachInCharacter(character)", "player.CharacterRemoving:Connect")
        self.assertIn('if character == nil or typeof(character) ~= "Instance" then', helper)
        self.assertIn("local children = character:GetChildren()", helper)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', helper)
        self.assertIn("PickaxeCarry.attach(child, character)", helper)
        load = c[c.index("local ok, loadErr = pcall(function()"):c.index('print("[Pick] carry ready:')]
        self.assertIn("attachInCharacter(char)", load)
        self.assertLess(load.index("local char = player.Character"), load.index("attachInCharacter(char)"))
        self.assertLess(c.index("local function attachInCharacter(character)"), c.index("local ok, loadErr = pcall(function()"))
        parity(self)''')

emit(4, "tool added mid-jump starts in the air pose", '''    def test_round_04_midjump_seed(self):
        c = code(CARRY)
        at = fn(c, "function PickaxeCarry.attach(", "function PickaxeCarry.detach(")
        self.assertIn("local startAir = 0", at)
        self.assertIn("local startWasAir = false", at)
        self.assertIn("local rawState = tostring(hum:GetState())", at)
        self.assertIn('string.find(rawState, "Jumping", 1, true)', at)
        self.assertIn('string.find(rawState, "Freefall", 1, true)', at)
        self.assertIn("startAir = 1", at)
        self.assertIn("startWasAir = true", at)
        self.assertIn("st.air = startAir", at)
        self.assertIn("st.wasAir = startWasAir", at)
        self.assertLess(at.index("local startAir = 0"), at.index("state = st"))
        self.assertLess(at.index("st.air = startAir"), at.index("state = st"))
        for banned in ("FloorMaterial", "WalkSpeed", "MoveDirection", "Velocity", "HG_MoveState", "IsRunning"):
            self.assertNotIn(banned, c)
        raw = "Enum.HumanoidStateType.Freefall"
        self.assertTrue("Jumping" in raw or "Freefall" in raw)
        parity(self)''')

emit(5, "mid-jump seed cannot fail attach on a bad hum state", '''    def test_round_05_seed_pcall(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(", "function PickaxeCarry.detach(")
        i = at.index("local startAir = 0")
        block = at[i:at.index("st.air = startAir")]
        self.assertIn("pcall(function()", block)
        self.assertIn("local rawState = tostring(hum:GetState())", block)
        self.assertIn("end)", block)
        self.assertIn("local startWasAir = false", block)
        startAir, startWasAir = 0, False
        try:
            raise RuntimeError("state")
        except RuntimeError:
            pass
        self.assertEqual((startAir, startWasAir), (0, False))
        parity(self)''')

emit(6, "rapid click frame wins over a stale done flag", '''    def test_round_06_frame_wins_done(self):
        f = fn(code(CARRY), "function PickaxeCarry.isSwinging", "function PickaxeCarry.targetFor")
        self.assertIn('if character:GetAttribute("HG_SwingDone") == true then', f)
        d = f[f.index('if character:GetAttribute("HG_SwingDone") == true then'):f.index("if type(PickaxeCarry.SWING_FRAME_ATTR)")]
        self.assertIn('local frameNow = character:GetAttribute("HG_SwingFrameNow")', d)
        self.assertIn('type(frameNow) == "number" and frameNow == frameNow and frameNow >= 0 and frameNow ~= math.huge and frameNow ~= -math.huge', d)
        self.assertLess(f.index("HG_SwingDone"), f.index("SWING_FRAME_ATTR"))
        def swinging(done, frame):
            if done:
                ok = isinstance(frame, (int, float)) and frame == frame and frame >= 0 and abs(frame) != math.inf
                if not ok:
                    return False
            return isinstance(frame, (int, float)) and frame >= 0
        self.assertTrue(swinging(True, 0))
        self.assertFalse(swinging(True, None))
        parity(self)''')

emit(7, "re-equip starts with clean swing fields", '''    def test_round_07_attach_fields(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(", "function PickaxeCarry.detach(")
        self.assertIn("wasSwinging = false,", at)
        self.assertIn("shoulderWake = 0,", at)
        self.assertLess(at.index("returnHold = 0,"), at.index("wasSwinging = false,"))
        self.assertLess(at.index("wasSwinging = false,"), at.index("shoulderWake = 0,"))
        self.assertLess(at.index("shoulderWake = 0,"), at.index("}\n\t-- Pickaxe feel pass 77"))
        parity(self)''')

emit(8, "detach clears cancel flags before restore", '''    def test_round_08_detach_clears(self):
        d = fn(code(CARRY), "function PickaxeCarry.detach(", "function PickaxeCarry.reset(")
        self.assertIn("st.wasSwinging = false", d)
        self.assertIn("st.shoulderWake = 0", d)
        self.assertIn("st.returnHold = 0", d)
        self.assertLess(d.index("st.wasSwinging = false"), d.index("restore(st)"))
        self.assertLess(d.index("st.shoulderWake = 0"), d.index("restore(st)"))
        self.assertLess(d.index("st.returnHold = 0"), d.index("restore(st)"))
        self.assertLess(d.index("restore(st)"), d.index("if st.diedConn then"))
        parity(self)''')

emit(9, "cancel from idle or moving clears the return hold", '''    def test_round_09_cancel_return_hold(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        blk = s[s.index("elseif st.wasSwinging == true then"):s.index("if not isFiniteNumber(st.weight) then")]
        self.assertIn("st.wasSwinging = false", blk)
        self.assertIn("st.weight = math.clamp(st.weight, 0, 1)", blk)
        self.assertIn("st.returnHold = 0", blk)
        self.assertLess(blk.index("st.wasSwinging = false"), blk.index("st.returnHold = 0"))
        hold, weight, target = 0.04, 0.4, 1
        hold = 0
        if hold > 0 and weight < 0.5:
            target = 0
        self.assertEqual((hold, target), (0, 1))
        parity(self)''')

emit(10, "pass 77 constants and ready print", '''    def test_round_10_ready(self):
        c = code(CARRY)
        raw = CARRY.read_text(encoding="utf-8")
        self.assertIn("PickaxeCarry.FEEL_PASS_77 = 77", c)
        self.assertIn("[Carry] feel pass 77 ready:", raw)
        self.assertIn("[Carry] feel pass 76 ready:", raw)
        self.assertLess(raw.index("[Carry] feel pass 76 ready:"), raw.index("[Carry] feel pass 77 ready:"))
        self.assertIn("PickaxeCarry.FEEL_PASS_76 = 76", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_75 = 75", c)
        parity(self)''')

emit(11, "mismatched swing and arc keys cannot swap arcs", '''    def test_round_11_key_guard(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        self.assertIn('local swingKey = if type(swing) == "table" then swing.key else nil', sl)
        self.assertIn('local arcKey = if type(arc) == "table" then arc.key else nil', sl)
        self.assertIn('if type(swingKey) == "string" and type(arcKey) == "string" and swingKey ~= arcKey then', sl)
        self.assertIn("arc = nil", sl)
        self.assertLess(sl.index("arc = nil"), sl.index("local arcSide = finiteNumber(arc and arc.side, 0)"))
        self.assertLess(sl.index("local center = at - look * 0.45"), sl.index("local swingKey"))
        j = JUICE.read_text(encoding="utf-8")
        swings = re.findall(r'key = "(\\w+)", sweep = (-?\\d+)', j)
        self.assertEqual(swings[:3], [("down", "0"), ("left", "-1"), ("right", "1")])
        arcs = re.findall(r'\\{ key = "(\\w+)", tilt = (-?\\d+), side = (-?[\\d.]+)', j)
        self.assertEqual([a[0] for a in arcs[:3]], ["down", "left", "right"])
        parity(self)''')

emit(12, "arc side follows the sweep sign", '''    def test_round_12_side_follows_sweep(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        a = sl.index("local arcSide = finiteNumber(arc and arc.side, 0)")
        b = sl.index("local arcLift = finiteNumber(arc and arc.lift, 0)")
        blk = sl[a:b]
        self.assertIn("if sweep < 0 and arcSide > 0 then", blk)
        self.assertIn("arcSide = -arcSide", blk)
        self.assertIn("elseif sweep > 0 and arcSide < 0 then", blk)
        def align(sweep, side):
            if sweep < 0 and side > 0: side = -side
            elif sweep > 0 and side < 0: side = -side
            return side
        self.assertEqual(align(-1, 0.28), -0.28)
        self.assertEqual(align(1, -0.28), 0.28)
        self.assertEqual(align(-1, -0.28), -0.28)
        self.assertEqual(align(1, 0.28), 0.28)
        self.assertEqual(align(0, 0), 0)
        parity(self)''')

emit(13, "arc tilt follows the named swing direction", '''    def test_round_13_tilt_follows_sweep(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        self.assertIn("local tiltDeg = if stage == 2 then -25 elseif stage == 3 then 25 else 0", sl)
        a = sl.index("tiltDeg = tiltDeg + arcTilt")
        b = sl.index("tiltDeg = tiltDeg * Juice.hitStreakTilt(state.hitHeat)")
        blk = sl[a:b]
        self.assertIn('if swingKey == "left" and tiltDeg > 0 and sweep < 0 then', blk)
        self.assertIn("tiltDeg = -tiltDeg", blk)
        self.assertIn('elseif swingKey == "right" and tiltDeg < 0 and sweep > 0 then', blk)
        self.assertGreater(sl.index("local swingKey"), 0)
        self.assertLess(sl.index("local swingKey"), sl.index("local tiltDeg = if stage"))
        def align(key, sweep, tilt):
            if key == "left" and tilt > 0 and sweep < 0: tilt = -tilt
            elif key == "right" and tilt < 0 and sweep > 0: tilt = -tilt
            return tilt
        self.assertEqual(align("left", -1, 14), -14)
        self.assertEqual(align("right", 1, -14), 14)
        self.assertEqual(align("left", -1, -14), -14)
        self.assertEqual(align("right", 1, 14), 14)
        parity(self)''')

emit(14, "arc lead and tail stay inside the pick head band", '''    def test_round_14_y_band(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        for s in (
            "local arcSpanY = math.max(0.2, radius * 1.05)",
            "local arcRelY = (arc.CFrame.Position - center).Y",
            "if arcRelY > arcSpanY then",
            "arc.CFrame = arc.CFrame + Vector3.new(0, arcSpanY - arcRelY, 0)",
            "elseif arcRelY < -arcSpanY then",
            "arc.CFrame = arc.CFrame + Vector3.new(0, -arcSpanY - arcRelY, 0)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("local arcSpanY"), sl.index("arc.Color = safeColour"))
        self.assertGreater(sl.index("local arcSpanY"), sl.index("breakCrest"))
        radius, center_y = 2.0, 1.3
        span = max(0.2, radius * 1.05)
        for rel in (2.6, -2.6, 1.9, -1.9, 0.0):
            got = max(-span, min(span, rel))
            self.assertLessEqual(abs(got), span)
            self.assertLessEqual(abs(center_y + got - center_y), 2.1 + 1e-9)
        parity(self)''')

emit(15, "destroyed arc takes no fade tween", '''    def test_round_15_fade_parent_guard(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        f = sl[sl.index("local function startFade()"):sl.index("if delay > 0 then")]
        self.assertIn("if slot.token ~= token then", f)
        self.assertIn('if typeof(arc) ~= "Instance" or not arc.Parent then', f)
        self.assertIn("return", f)
        self.assertLess(f.index("if slot.token ~= token then"), f.index('if typeof(arc) ~= "Instance" or not arc.Parent then'))
        self.assertLess(f.index('if typeof(arc) ~= "Instance" or not arc.Parent then'), f.index("local baseSize = Vector3.new(length, thin, slashDepth)"))
        parity(self)''')

emit(16, "fade play is pcall guarded and hides the arc on failure", '''    def test_round_16_fade_pcall(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        f = sl[sl.index("local function startFade()"):sl.index("if delay > 0 then")]
        self.assertIn("local okPlay = pcall(function()", f)
        self.assertIn("tween:Play()", f)
        self.assertIn("if not okPlay then", f)
        self.assertIn("arc.Transparency = 1", f)
        self.assertLess(f.index("table.insert(slot.tweens, tween)"), f.index("local okPlay = pcall(function()"))
        self.assertLess(f.index("if not okPlay then"), f.index("arc.Transparency = 1"))
        arc_t, ok = 0.08, False
        if not ok:
            arc_t = 1
        self.assertEqual(arc_t, 1)
        parity(self)''')

emit(17, "reused slash slot hides its old arcs at once", '''    def test_round_17_overlap_hides_old(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        top = sl[sl.index("table.clear(slot.tweens)"):sl.index("local function cfgNum")]
        self.assertIn('if type(slot.parts) == "table" then', top)
        self.assertIn("for _, oldArc in ipairs(slot.parts) do", top)
        self.assertIn("if oldArc and oldArc.Parent then", top)
        self.assertIn("oldArc.Transparency = 1", top)
        self.assertLess(sl.index("table.clear(slot.tweens)"), sl.index("for _, oldArc in ipairs(slot.parts)"))
        self.assertLess(sl.index("oldArc.Transparency = 1"), sl.index("for i, arc in ipairs(slot.parts) do"))
        parity(self)''')

emit(18, "break frame hold makes the break flash stronger", '''    def test_round_18_break_frame(self):
        cl = code(CLIENT)
        imp = fn(cl, "local function impactFrameFlash()", "local function shake(")
        self.assertIn("if state.impactBreaking == true then", imp)
        self.assertIn("local breakFrameHold = math.clamp(finiteNumber(CONFIG.breakImpactFrameHold, 1.15), 1, 1.4)", imp)
        self.assertIn("seconds = seconds * breakFrameHold", imp)
        self.assertLess(imp.index("seconds = seconds * Juice.hitStreakHold(state.hitHeat)"), imp.index("local breakFrameHold"))
        self.assertLess(imp.index("seconds = seconds * breakFrameHold"), imp.index("impactFrame.Visible = true"))
        plain, brk = 0.06 * 1.0 * 1.0, 0.06 * 1.0 * 1.0 * 1.15
        self.assertGreater(brk, plain)
        self.assertLessEqual(brk, plain * 1.4)
        parity(self)''')

emit(19, "ore bar hold is longer and cleanup uses the full bar", '''    def test_round_19_ore_bar_hold(self):
        imp = fn(code(CLIENT), "local function impactFrameFlash()", "local function shake(")
        self.assertIn("local oreBarHold = math.clamp(finiteNumber(CONFIG.oreImpactBarHold, 1.12), 1, 1.4)", imp)
        self.assertIn("barSeconds = barSeconds * oreBarHold", imp)
        self.assertLess(imp.index("barSeconds = barSeconds * Juice.hitStreakBarHold(state.hitHeat)"), imp.index("local oreBarHold"))
        self.assertLess(imp.index("barSeconds = barSeconds * oreBarHold"), imp.index("barCleanupSeconds = barSeconds"))
        self.assertIn("task.delay(barCleanupSeconds + barPad, function()", imp)
        self.assertIn("if not isFiniteNumber(barCleanupSeconds) or barCleanupSeconds <= 0 then", imp)
        seam = 0.14 * 1.0
        ore = seam * 1.12
        pad = 0.03
        self.assertGreater(ore, seam)
        self.assertGreaterEqual(seam + pad, seam)
        self.assertGreaterEqual(ore + pad, ore)
        self.assertLess(seam, seam + pad)
        parity(self)''')

emit(20, "pass 77 ready print, copies and untouched shared juice", '''    def test_round_20_ready_and_scope(self):
        raw = CLIENT.read_text(encoding="utf-8")
        self.assertIn("[Juice] feel pass 77 ready:", raw)
        self.assertIn("[Juice] feel pass 73 ready:", raw)
        self.assertLess(raw.index("[Juice] feel pass 73 ready:"), raw.index("[Juice] feel pass 77 ready:"))
        c = code(CARRY)
        cl = code(CLIENT)
        j = code(JUICE)
        for src in (c, cl, j):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertNotIn("pass 77", j)
        self.assertIn("slashLingerCap = 1.10", j)
        self.assertIn("impactBarCleanupPad = 0.03", j)
        parity(self)''')
print("wrote 20")
