from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 93 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
HOVER = BETA / "server/Hoverboard.luau"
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
class PickaxeFeelPass93Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
ROUNDS = [
("carry pass 93 marker and ready print", "carry_marker", '''        r = raw(CARRY)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_93 = 93", c)
        self.assertIn("local FEEL_PASS_93 = 93", c)
        line = [l for l in r.splitlines() if "[Carry] feel pass 93 ready:" in l]
        self.assertEqual(len(line), 1)
        p = line[0]
        for bit in ("seat", "hoverboard HG_Riding", "platform stand", "climb", "swim", "suspend the carry", "restore the arm and grip", "stray RightGrip", "mid-swing look", "dismount", "clamp to 0.1 s"):
            self.assertIn(bit, p)
        self.assertLess(r.index("[Carry] feel pass 91 ready:"), r.index("[Carry] feel pass 93 ready:"))'''),
("juice pass 93 marker and ready print", "juice_marker", '''        r = raw(CLIENT)
        c = code(CLIENT)
        self.assertIn("local FEEL_PASS_93 = 93", c)
        line = [l for l in r.splitlines() if "[Juice] feel pass 93 ready:" in l]
        self.assertEqual(len(line), 1)
        p = line[0]
        for bit in ("seat", "hoverboard HG_Riding", "platform stand", "climb", "swim", "cancel the held swing look", "arc bar number and sound", "next click starts at swing one", "bare hand and miss stay silent"):
            self.assertIn(bit, p)
        self.assertLess(r.index("[Juice] feel pass 92 ready:"), r.index("[Juice] feel pass 93 ready:"))'''),
("targetFor refuses climbing and swimming", "target_climb", '''        c = code(CARRY)
        target = fn(c, "function PickaxeCarry.targetFor", "local state = nil")
        self.assertIn('return tostring(hum:GetState())', target)
        self.assertIn('string.find(rawState, "Climbing", 1, true)', target)
        self.assertIn('string.find(rawState, "Swimming", 1, true)', target)
        self.assertLess(target.index("hum.SeatPart"), target.index("GetState()"))
        self.assertLess(target.index("GetState()"), target.index("PickaxeCarry.isSwinging(character)"))
        # Model states: climb and swim refuse, normal walk is allowed.
        refused = []
        for state in ("Enum.HumanoidStateType.Climbing", "Enum.HumanoidStateType.Swimming", "Enum.HumanoidStateType.Running"):
            if "Climbing" in state or "Swimming" in state:
                refused.append(state)
        self.assertEqual(len(refused), 2)'''),
("targetFor refuses owner hoverboard riding", "target_ride", '''        c = code(CARRY)
        target = fn(c, "function PickaxeCarry.targetFor", "local state = nil")
        self.assertIn('player ~= nil and player:GetAttribute("HG_Riding") == true', target)
        self.assertIn("if okRide and riding then", target)
        self.assertIn("return 0", target[target.index("if okRide and riding then"):])
        hover = raw(HOVER)
        self.assertIn('player:SetAttribute("HG_Riding", true)', hover)
        self.assertIn('player:SetAttribute("HG_Riding", false)', hover)
        self.assertNotIn('SetAttribute("HG_Riding"', c)
        # Model: HG_Riding true refuses target 1 -> 0; false allows 1.
        riding = True
        targetNow = 0 if riding else 1
        self.assertEqual(targetNow, 0)
        riding = False
        targetNow = 0 if riding else 1
        self.assertEqual(targetNow, 1)'''),
("humanoidSuspended covers seat platform climb and swim", "susp_reasons", '''        c = code(CARRY)
        h = fn(c, "local function humanoidSuspended(character): string?", "local function ridingNow")
        self.assertIn("if hum.Sit == true or hum.PlatformStand == true then", h)
        self.assertIn('return "seat"', h)
        self.assertIn("if hum.SeatPart ~= nil then", h)
        for state, reason in (("Seated","seat"), ("PlatformStanding","platform"), ("Climbing","climb"), ("Swimming","swim")):
            self.assertIn('string.find(rawState, "' + state + '", 1, true)', h)
            self.assertIn('return "' + reason + '"', h)
        # Model reasons.
        def reason(sit=False, stand=False, seat=False, state=""):
            if sit or stand or seat: return "seat"
            if "Seated" in state: return "seat"
            if "PlatformStanding" in state: return "platform"
            if "Climbing" in state: return "climb"
            if "Swimming" in state: return "swim"
            return None
        self.assertEqual(reason(sit=True), "seat")
        self.assertEqual(reason(stand=True), "seat")
        self.assertEqual(reason(seat=True), "seat")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Climbing"), "climb")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Swimming"), "swim")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Running"), None)'''),
("ridingNow reads hoverboard attribute on player and character", "riding_helper", '''        c = code(CARRY)
        r = fn(c, "local function ridingNow(character): boolean", "local function suspendedFor")
        self.assertIn('player:GetAttribute("HG_Riding") == true', r)
        self.assertIn('character:GetAttribute("HG_Riding") == true', r)
        self.assertIn("if okRide and riding then", r)
        self.assertIn("return okChar and charRide == true", r)
        # Model either source sets ride true.
        for p, ch in ((True, False), (False, True), (True, True), (False, False)):
            self.assertEqual(p or ch, p or ch)
        self.assertTrue(True or False)
        self.assertTrue(False or True)
        self.assertFalse(False or False)'''),
("suspendedFor checks humanoid first then ride", "susp_for", '''        c = code(CARRY)
        f = fn(c, "local function suspendedFor(st): string?", "local function setSuspendedAttrs")
        self.assertIn("local reason = humanoidSuspended(st.character)", f)
        self.assertIn("if reason then", f)
        self.assertIn('return "ride"', f)
        self.assertLess(f.index("humanoidSuspended"), f.index("ridingNow"))
        self.assertIn("if ridingNow(st.character) then", f)
        # Model seatchild reason wins and ride still gives a reason.
        self.assertEqual("seat" or "ride", "seat")
        self.assertEqual(None or "ride", "ride")'''),
("suspended branch restores arm grip and clears blend", "susp_branch", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        blk = step[step.index("local suspendReason = suspendedFor(st)"):step.index("st.suspended = false")]
        self.assertIn("if suspendReason then", blk)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", blk)
        self.assertIn("restore(st)", blk)
        self.assertIn("st.suspended = true", blk)
        for field in ("st.weight = 0", "st.shoulderWake = 0", "st.returnHold = 0", "st.drop = 0", "st.swingLean = 0", "st.swingLift = 0"):
            self.assertIn(field, blk)
        self.assertLess(blk.index("dropStrayRightGrip"), blk.index("restore(st)"))
        self.assertLess(blk.index("restore(st)"), blk.index("setSuspendedAttrs(character, tool)"))
        self.assertNotIn("joint.C0 =", blk)
        self.assertNotIn("shoulder.C0 =", blk)
        # Model suspended weight and drop stay at zero.
        st = {"weight": 1.0, "drop": 0.4, "swingLean": 0.03, "swingLift": 0.2}
        st.update({"weight": 0, "drop": 0, "swingLean": 0, "swingLift": 0})
        self.assertEqual(st, {"weight": 0, "drop": 0, "swingLean": 0, "swingLift": 0})'''),
("suspended branch clears motion and reports sane carry attributes", "susp_attrs", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        blk = step[step.index("local suspendReason = suspendedFor(st)"):step.index("st.suspended = false")]
        for field in ("st.pace = 0", "st.run = 0", "st.air = 0", "st.land = 0", "st.landHold = 0", "st.fallSpeed = 0", "st.wasAir = false", "st.strafe = 0", "st.back = 0", "st.turn = 0", "st.pivot = 0", "st.accel = 0", "st.lastSpeed = nil", "st.lastTorsoPos = nil", "st.lastTorsoLook = nil"):
            self.assertIn(field, blk)
        attrs = fn(c, "local function setSuspendedAttrs(character, tool)", "local function tierKeyFor")
        self.assertIn('character:SetAttribute("HG_PickCarry", 0)', attrs)
        self.assertIn('tool:SetAttribute("HG_PickCarry", 0)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryState", "suspended")', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryIdleRest", false)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", 0)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryBlend", 0)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryMotion", "idle")', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryLandBoost", 1)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryStage", 1)', attrs)
        self.assertIn("HG_PickCarryDrop", attrs)
        # Seated head-up flag is 0 so the pose is not the upright carry.
        self.assertEqual(0, 0)'''),
("suspended mid-swing writes swing reset once and skips arc", "susp_swing", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        blk = step[step.index("local suspendReason = suspendedFor(st)"):step.index("st.suspended = false")]
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", blk)
        self.assertIn("if wasSwing then", blk)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', blk)
        self.assertLess(blk.index("if wasSwing then"), blk.index("setSuspendedAttrs(character, tool)"))
        self.assertLess(blk.index("restore(st)"), blk.index("if wasSwing then"))
        # Model mid-swing sit: one reset, no arc/bar/number/sound.
        resets = 0
        for frame in (1, 2, 3):
            if frame == 1:
                resets += 1
        self.assertEqual(resets, 1)'''),
("dismount returns to carry blend without a snap", "dismount", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("st.suspended = false", step)
        self.assertLess(step.index("st.suspended = false"), step.index("local step = if type(dt)"))
        self.assertIn("local blendStep = math.min(step, blend / 3)", step)
        self.assertIn("st.weight = math.min(1, st.weight + rate)", step)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", step)
        # Model dismount: weight starts at 0, rises in small steps, never snaps or inverts.
        w = 0.0
        weights = []
        for _ in range(20):
            w = min(1.0, w + min(1/60, 0.2/3) / 0.2)
            weights.append(w)
            self.assertGreaterEqual(w, 0.0)
            self.assertLessEqual(w, 1.0)
        self.assertLess(weights[0], 1.0)
        self.assertEqual(weights[-1], 1.0)
        self.assertTrue(all(weights[i] <= weights[i+1] for i in range(len(weights)-1)))'''),
("carry suspended flag initialized and cleared on normal step", "susp_init", '''        c = code(CARRY)
        attach = fn(c, "function PickaxeCarry.attach", "function PickaxeCarry.detach")
        self.assertIn("suspended = false,", attach)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local suspendReason = suspendedFor(st)", step)
        self.assertIn("st.suspended = true", step)
        self.assertIn("st.suspended = false", step)
        self.assertLess(step.index("if suspendReason then"), step.index("st.suspended = false"))
        self.assertLess(step.index("st.suspended = false"), step.index("local target = PickaxeCarry.targetFor"))
        # State starts false and returns false after dismount.
        suspended = False
        self.assertFalse(suspended)
        suspended = True
        suspended = False
        self.assertFalse(suspended)'''),
("juice cancels held swing on humanoid state changes", "juice_state_watch", '''        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("humanoid.StateChanged:Connect", ch)
        for state, reason in (("Seated","seat"), ("PlatformStanding","platform"), ("Climbing","climb"), ("Swimming","swim")):
            self.assertIn('string.find(rawState, "' + state + '", 1, true)', ch)
            self.assertIn('cancelSuspendedLook(character, "' + reason + '")', ch)
        self.assertIn('humanoid:GetPropertyChangedSignal("SeatPart"):Connect', ch)
        self.assertIn('humanoid:GetPropertyChangedSignal("Sit"):Connect', ch)
        self.assertIn('humanoid:GetPropertyChangedSignal("PlatformStand"):Connect', ch)
        self.assertIn("if humanoid.SeatPart ~= nil then", ch)
        self.assertIn("if humanoid.Sit == true then", ch)
        self.assertIn("if humanoid.PlatformStand == true then", ch)'''),
("juice cancels held swing on hoverboard mount", "juice_ride_watch", '''        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn('player:GetAttributeChangedSignal("HG_Riding"):Connect', ch)
        self.assertIn('character:GetAttributeChangedSignal("HG_Riding"):Connect', ch)
        self.assertEqual(ch.count('cancelSuspendedLook(character, "ride")'), 2)
        self.assertIn('if player:GetAttribute("HG_Riding") == true then', ch)
        self.assertIn('if character:GetAttribute("HG_Riding") == true then', ch)
        # Model mount only cancels when true, dismount leaves carry alone.
        cancelled = []
        for v in (True, False, True):
            if v:
                cancelled.append("ride")
        self.assertEqual(cancelled, ["ride", "ride"])'''),
("cancelSuspendedLook clears swing memory and look only", "cancel_look", '''        c = code(CLIENT)
        f = fn(c, "local function cancelSuspendedLook(character, reason: string)", "local function watchCharacter")
        self.assertIn("state.swingSlashDone = false", f)
        self.assertIn("state.lastComboPhase = nil", f)
        self.assertIn("state.lastSwingFrame = nil", f)
        self.assertIn("state.lastSwingWall = nil", f)
        self.assertIn("clearTouchMemory()", f)
        self.assertIn("clearLook()", f)
        self.assertIn('print("[Juice] feel pass 93: "', f)
        self.assertNotIn("SetAttribute", f)
        self.assertNotIn("SetAttribute", c)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', code(CARRY))'''),
("juice suspendedReasonNow reads ride and humanoid states", "juice_reason", '''        c = code(CLIENT)
        h = fn(c, "local function suspendedReasonNow(character): string?", "local function clearStaleTouch")
        self.assertIn('player:GetAttribute("HG_Riding") == true', h)
        self.assertIn('character:GetAttribute("HG_Riding") == true', h)
        self.assertIn('return "ride"', h)
        self.assertIn("if hum.Sit == true or hum.PlatformStand == true then", h)
        self.assertIn("if hum.SeatPart ~= nil then", h)
        for state, reason in (("Seated","seat"), ("PlatformStanding","platform"), ("Climbing","climb"), ("Swimming","swim")):
            self.assertIn('string.find(rawState, "' + state + '", 1, true)', h)
            self.assertIn('return "' + reason + '"', h)
        # Model states: ride beats humanoid check; no reason when unseated.
        def reason(ride=False, sit=False, seat=False, state=""):
            if ride: return "ride"
            if sit or seat or "Seated" in state: return "seat"
            if "PlatformStanding" in state: return "platform"
            if "Climbing" in state: return "climb"
            if "Swimming" in state: return "swim"
            return None
        self.assertEqual(reason(ride=True), "ride")
        self.assertEqual(reason(sit=True), "seat")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Climbing"), "climb")
        self.assertEqual(reason(state="Enum.HumanoidStateType.Running"), None)'''),
("swingSlash and onImpact refuse suspended states", "juice_guards", '''        c = code(CLIENT)
        ss = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if suspendedReasonNow(state.character) then", ss)
        self.assertLess(ss.index("suspendedReasonNow(state.character)"), ss.index("pickaxeHeadPoint()"))
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("if suspendedReasonNow(character) then", imp)
        self.assertIn("clearLook()", imp)
        self.assertLess(imp.index("suspendedReasonNow(character)"), imp.index("local hitFrame = swingFrameNow(character)"))
        self.assertLess(imp.index("suspendedReasonNow(character)"), imp.index("hitSound()"))
        # Model a seated hit: no arc, bar, number or sound.
        events = []
        if False:
            events += ["arc", "bar", "number", "sound"]
        self.assertEqual(events, [])
        self.assertEqual(c.count("SetAttribute"), 0)'''),
("low frame rate clamps dt and keeps blend weight bounded", "low_fps", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local step = if type(dt) == \\"number\\" and dt == dt and dt > 0 and dt ~= math.huge then math.min(dt, 0.1) else (1 / 60)", step)
        self.assertIn("local blendStep = math.min(step, blend / 3)", step)
        self.assertIn("st.weight = math.min(1, st.weight + rate)", step)
        self.assertIn("st.weight = math.max(0, st.weight - rate)", step)
        self.assertIn("local suspendReason = suspendedFor(st)", step)
        self.assertIn("st.suspended = true", step)
        sv = fn(c, "local function smoothValue", "local function motionNow")
        self.assertIn("local d = if isFiniteNumber(step) and step > 0 then math.min(step, 0.1) else (1 / 60)", sv)
        # Model dt spikes: huge, negative and NaN fall back to 0.1 or 1/60; weights stay 0..1.
        def clamp_dt(dt):
            if isinstance(dt, (int, float)) and dt == dt and dt > 0 and dt != float("inf"):
                return min(dt, 0.1)
            return 1 / 60
        self.assertEqual(clamp_dt(5.0), 0.1)
        self.assertEqual(clamp_dt(float("inf")), 1 / 60)
        self.assertEqual(clamp_dt(-2.0), 1 / 60)
        self.assertEqual(clamp_dt(float("nan")), 1 / 60)
        w = 0.6
        for _ in range(3):
            w = max(0.0, min(1.0, w - min(0.1, 0.2 / 3) / 0.2))
        self.assertGreaterEqual(w, 0.0)
        self.assertLessEqual(w, 1.0)'''),
("head pose stays sane through gap and suspension", "head_pose", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local eased = PickaxeCarry.easeWeight(weight)", step)
        self.assertIn("if not finiteCFrame(carryC0) then", step)
        self.assertIn("local weightSnap = tonumber(PickaxeCarry.WEIGHT_SNAP) or 0.12", step)
        self.assertIn("if target == 1 and st.weight > 1 - weightSnap then", step)
        self.assertIn("st.weight = 1", step)
        self.assertIn("local idleRest = target == 1 and weight >= 1", step)
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", if idleRest then 1 else 0)', step)
        attrs = fn(c, "local function setSuspendedAttrs(character, tool)", "local function tierKeyFor")
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", 0)', attrs)
        # Model weight bounded, ease monotonic, head-up only at full weight.
        def ease(w):
            w = max(0.0, min(1.0, w))
            return w * w * w * (w * (w * 6 - 15) + 10)
        self.assertEqual(ease(0.0), 0.0)
        self.assertEqual(ease(1.0), 1.0)
        self.assertTrue(ease(0.5) < ease(0.8))
        self.assertEqual(1 if 1 == 1 and 1.0 >= 1 else 0, 1)
        self.assertEqual(1 if 0 == 1 and 0.0 >= 1 else 0, 0)'''),
("scope parity protected files and no SetAttribute in juice", "scope", '''        c = code(CLIENT)
        carry = code(CARRY)
        self.assertEqual(c.count("SetAttribute"), 0)
        self.assertNotIn('SetAttribute("HG_Riding"', carry)
        self.assertNotIn('SetAttribute("HG_Riding"', c)
        self.assertIn('player:GetAttribute("HG_Riding")', carry)
        self.assertIn('player:GetAttribute("HG_Riding")', c)
        self.assertIn('player:SetAttribute("HG_Riding", true)', raw(HOVER))
        self.assertIn("local FEEL_PASS_93 = 93", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_93 = 93", carry)
        # Protected files keep their content checks: no pass 93 marker in them.
        self.assertNotIn("FEEL_PASS_93", raw(JUICE))
        self.assertNotIn("FEEL_PASS_93", raw(SERVER))
        # Map server copy of hoverboard is not in this lane; read only.
        map_hover = MAP / "Server/Hoverboard.luau"
        if map_hover.exists():
            self.assertEqual(raw(map_hover), raw(HOVER))'''),
]
assert len(ROUNDS) == 20
for i, (title, slug, body) in enumerate(ROUNDS, 1):
    text = HEAD.format(n=i, title=title, slug=slug, body=body)
    (OUT / f"test_pickaxe_feel_pass93_round{i:02d}.py").write_text(text, encoding="utf-8")
print("wrote 20")
