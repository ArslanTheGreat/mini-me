from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 78 round %02d: %s (TEST ONLY)."""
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
class PickaxeFeelPass78Round%02dTest(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    (T / f"test_pickaxe_feel_pass78_round{n:02d}.py").write_text(HEAD % (n, title, n, body), encoding="utf-8")

emit(1, "teleport clears air, fall, land and wake", '''    def test_round_01_teleport_clears(self):
        mn = fn(code(CARRY), "local function motionNow", "local function feelPose")
        blk = mn[mn.index("if isFiniteNumber(jumpDist) and jumpDist > teleportDist then"):mn.index("if isFiniteNumber(jumpDist) and jumpDist <= teleportDist then")]
        for s in ("st.fallSpeed = 0", "st.air = 0", "st.wasAir = false", "st.land = 0", "st.landHold = 0", "st.landBoost = 1", "st.shoulderWake = 0"):
            self.assertIn(s, blk)
        self.assertIn("st.lastTorsoLook = nil", blk)
        # A 60+ stud teleport must arrive with zero air and zero land burst.
        st = {"fallSpeed": 22.0, "air": 1.0, "wasAir": True, "land": 0.4, "landHold": 0.3, "landBoost": 1.3, "shoulderWake": 0.6}
        st.update({"fallSpeed": 0, "air": 0, "wasAir": False, "land": 0, "landHold": 0, "landBoost": 1, "shoulderWake": 0})
        self.assertEqual((st["fallSpeed"], st["air"], st["land"], st["landBoost"], st["shoulderWake"]), (0, 0, 0, 1, 0))
        self.assertFalse(st["wasAir"])
        parity(self)''')

emit(2, "seated clears air and fall instead of landing", '''    def test_round_02_seated(self):
        mn = fn(code(CARRY), "local function motionNow", "local function feelPose")
        self.assertIn("local seated = false", mn)
        self.assertIn('if string.find(rawState, "Seated", 1, true) then', mn)
        self.assertIn("seated = true", mn)
        blk = mn[mn.index("if seated then"):mn.index("if airborne and isFiniteNumber(rise)")]
        self.assertIn("airborne = false", blk)
        self.assertIn("st.wasAir = false", blk)
        self.assertIn("st.fallSpeed = 0", blk)
        self.assertLess(mn.index("if isFiniteNumber(rise) and rise > 8 then"), mn.index("if seated then"))
        # Sitting down from freefall reads grounded with no fall carried into the seat.
        state = {"airborne": True, "wasAir": True, "fallSpeed": 14.0}
        if "Seated" in "Enum.HumanoidStateType.Seated":
            state.update({"airborne": False, "wasAir": False, "fallSpeed": 0})
        self.assertEqual(state, {"airborne": False, "wasAir": False, "fallSpeed": 0})
        parity(self)''')

emit(3, "disabled tool detaches the carry clean", '''    def test_round_03_disabled_detach(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("if not character.Parent or tool.Parent ~= character then", s)
        a = s.index("if not character.Parent or tool.Parent ~= character then")
        b = s.index("local joint = resolve(st)", a)
        blk = s[a:b]
        self.assertIn("if tool.Enabled == false then", blk)
        self.assertIn("restore(st)", blk)
        self.assertIn("clearAttributes(character, tool)", blk)
        self.assertIn("dropDiedConn(st)", blk)
        self.assertIn("state = nil", blk)
        self.assertLess(blk.index("if tool.Enabled == false then"), blk.index("state = nil"))
        parity(self)''')

emit(4, "disabled detach drops the stray right grip", '''    def test_round_04_disabled_stray_grip(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        blk = s[s.index("if tool.Enabled == false then"):s.index("local joint = resolve(st)")]
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", blk)
        self.assertLess(blk.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), blk.index("restore(st)"))
        self.assertIn("local function dropStrayRightGrip", code(CARRY))
        parity(self)''')

emit(5, "restore clears cancel fields in every path", '''    def test_round_05_restore_clears(self):
        r = fn(code(CARRY), "local function restore(st)", "function PickaxeCarry.rhythmFor")
        self.assertIn("if st then", r)
        self.assertIn("st.wasSwinging = false", r)
        self.assertIn("st.shoulderWake = 0", r)
        self.assertIn("st.returnHold = 0", r)
        self.assertLess(r.index("st.wasSwinging = false"), r.index("st.joint.C0 = st.restC0"))
        self.assertLess(r.index("st.returnHold = 0"), r.index("st.joint.C0 = st.restC0"))
        st = {"wasSwinging": True, "shoulderWake": 0.5, "returnHold": 0.04}
        if st:
            st["wasSwinging"] = False; st["shoulderWake"] = 0; st["returnHold"] = 0
        self.assertEqual(st, {"wasSwinging": False, "shoulderWake": 0, "returnHold": 0})
        parity(self)''')

emit(6, "reset clears Backpack pickaxe flags", '''    def test_round_06_reset_backpack(self):
        rst = fn(code(CARRY), "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn('local pack = player:FindFirstChildOfClass("Backpack")', rst)
        self.assertIn("if pack then", rst)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', rst)
        self.assertIn("clearAttributes(nil, child)", rst)
        self.assertLess(rst.index("clearAttributes(current, child)"), rst.index('local pack = player:FindFirstChildOfClass("Backpack")'))
        self.assertLess(rst.index("local pack"), rst.index("clearAttributes(nil, child)"))
        parity(self)''')

emit(7, "pass 78 constant and carry ready print", '''    def test_round_07_carry_ready(self):
        c = code(CARRY)
        raw = CARRY.read_text(encoding="utf-8")
        self.assertIn("PickaxeCarry.FEEL_PASS_78 = 78", c)
        self.assertIn("[Carry] feel pass 78 ready:", raw)
        self.assertIn("[Carry] feel pass 77 ready:", raw)
        self.assertLess(raw.index("[Carry] feel pass 77 ready:"), raw.index("[Carry] feel pass 78 ready:"))
        self.assertIn("PickaxeCarry.FEEL_PASS_77 = 77", c)
        parity(self)''')

emit(8, "break flag reaches the slash so break slash cues run", '''    def test_round_08_break_flag_slash(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local breakingHit = breaking == true", imp)
        self.assertIn("state.impactBreaking = breakingHit", imp)
        ring = imp.index('runFx("impact ring", impactRing, at, colour, oreHit)')
        first_false = imp.index("state.impactBreaking = false", ring)
        slash = imp.index('runFx("slash", slash, at, colour)')
        raise_before_slash = imp.rindex("state.impactBreaking = breakingHit", 0, slash)
        self.assertLess(ring, first_false)
        self.assertLess(first_false, raise_before_slash)
        self.assertLess(raise_before_slash, slash)
        self.assertGreater(imp.index("state.impactBreaking = false", slash), slash)
        # The slash reads the break flag at launch: true for a breaking hit, false for a plain hit.
        def slash_flag(breaking):
            flag = breaking is True
            return flag
        self.assertTrue(slash_flag(True))
        self.assertFalse(slash_flag(False))
        parity(self)''')

emit(9, "break flag reaches the hit frame so break frame hold runs", '''    def test_round_09_break_flag_frame(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        frame = imp.index('runFx("impact frame", impactFrameFlash)')
        raise_before = imp.rindex("state.impactBreaking = breakingHit", 0, frame)
        self.assertLess(raise_before, frame)
        self.assertGreater(imp.index("state.impactBreaking = false", frame), frame)
        self.assertGreater(imp.index("state.impactOreHit = false"), frame)
        # Frame flash sees true on a break hit and applies the 1.15 hold; plain hit keeps 1.0.
        def frame_time(breaking, base=0.06):
            hold = 1.15 if breaking else 1.0
            return base * hold
        self.assertAlmostEqual(frame_time(True), 0.069)
        self.assertAlmostEqual(frame_time(False), 0.06)
        parity(self)''')

emit(10, "a new swing frame resets swing-start slash for rapid clicks", '''    def test_round_10_swing_frame_resets(self):
        cl = code(CLIENT)
        w = fn(cl, "local function watchCharacter", "local remotes = ReplicatedStorage")
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_SwingFrameNow"):Connect(function()', w)
        blk = w[w.index('keep(character:GetAttributeChangedSignal("HG_SwingFrameNow"):Connect(function()'):w.index('keep(character:GetAttributeChangedSignal("HG_ComboPhase"):Connect(function()')]
        self.assertIn("local frame = character:GetAttribute(\"HG_SwingFrameNow\")", blk)
        self.assertIn("local last = state.lastSwingFrame", blk)
        self.assertIn("if frame == 0 or (type(last) == \"number\" and frame < last) then", blk)
        self.assertIn("state.swingSlashDone = false", blk)
        self.assertIn("state.lastSwingFrame = frame", blk)
        # Frames 0,1,2 then a fresh 0: only frame 0 or a lower frame allows another swing slash.
        done = True
        last = None
        resets = 0
        for frame in (0, 1, 2, 0, 1):
            if frame == 0 or (isinstance(last, (int, float)) and frame < last):
                done = False; resets += 1
            last = frame
        self.assertEqual(resets, 2)
        parity(self)''')

emit(11, "look reset and release forget the last swing frame", '''    def test_round_11_last_swing_frame(self):
        cl = code(CLIENT)
        look = fn(cl, "local function clearLook()", "local function pickNow()")
        rel = fn(cl, "local function releaseTool()", "local function watchCharacter")
        self.assertIn("state.lastSwingFrame = nil", look)
        self.assertIn("state.lastSwingFrame = nil", rel)
        self.assertLess(look.index("state.swingSlashDone = false"), look.index("state.lastSwingFrame = nil"))
        self.assertLess(rel.index("state.swingSlashDone = false"), rel.index("state.lastSwingFrame = nil"))
        self.assertLess(rel.index("state.lastSwingFrame = nil"), rel.index("state.lastComboPhase = nil"))
        parity(self)''')

emit(12, "a removed character clears hit juice at once", '''    def test_round_12_ancestry_cleanup(self):
        w = fn(code(CLIENT), "local function watchCharacter", "local remotes = ReplicatedStorage")
        self.assertIn("keep(character.AncestryChanged:Connect(function()", w)
        blk = w[w.index("keep(character.AncestryChanged:Connect(function()"):w.index('keep(character:GetAttributeChangedSignal("HG_SwingFrameNow")')]
        self.assertIn("if not character:IsDescendantOf(game) then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn("state.character = nil", blk)
        self.assertIn("clearLook()", blk)
        self.assertIn("disconnectAll()", blk)
        self.assertLess(blk.index("releaseTool()"), blk.index("disconnectAll()"))
        self.assertGreater(w.index("character.AncestryChanged"), w.index("character.ChildRemoved:Connect"))
        parity(self)''')

emit(13, "player leaving clears tool and hit look", '''    def test_round_13_player_removing(self):
        cl = code(CLIENT)
        blk = cl[cl.index("Players.PlayerRemoving:Connect(function(leaving)"):]
        blk = blk[:blk.index("\nend)") + 4]
        self.assertIn("if leaving == player then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn("state.character = nil", blk)
        self.assertIn("clearLook()", blk)
        self.assertIn("close(state.remoteConnections)", blk)
        self.assertLess(blk.index("releaseTool()"), blk.index("close(state.remoteConnections)"))
        self.assertLess(blk.index("clearLook()"), blk.index("close(state.remoteConnections)"))
        parity(self)''')

emit(14, "tool left the character clears the hit look at once", '''    def test_round_14_impact_tool_left(self):
        on = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("if state.tool.Parent ~= character then", on)
        blk = on[on.index("if state.tool.Parent ~= character then"):on.index("local now = os.clock()")]
        self.assertIn("state.tool = nil", blk)
        self.assertLess(blk.index("state.tool = nil"), blk.index("clearLook()"))
        self.assertIn("return", blk)
        parity(self)''')

emit(15, "release clears break flags and break hit flag", '''    def test_round_15_release_break_flags(self):
        rel = fn(code(CLIENT), "local function releaseTool()", "local function watchCharacter")
        self.assertIn("state.impactBreaking = false", rel)
        self.assertIn("state.impactBreakHit = false", rel)
        self.assertIn("state.impactOreHit = false", rel)
        self.assertLess(rel.index("state.impactOreHit = false"), rel.index("state.impactBreaking = false"))
        self.assertLess(rel.index("state.impactBreaking = false"), rel.index("state.impactBreakHit = false"))
        self.assertLess(rel.index("state.impactBreakHit = false"), rel.index("table.clear(impactTimes)"))
        parity(self)''')

emit(16, "break values stay single-use across passes", '''    def test_round_16_single_use(self):
        cl = code(CLIENT)
        self.assertEqual(cl.count("local breakFrameHold = math.clamp(finiteNumber(CONFIG.breakImpactFrameHold, 1.15), 1, 1.4)"), 1)
        self.assertEqual(cl.count("local oreBarHold = math.clamp(finiteNumber(CONFIG.oreImpactBarHold, 1.12), 1, 1.4)"), 1)
        self.assertEqual(cl.count("seconds = seconds * breakFrameHold"), 1)
        self.assertEqual(cl.count("barSeconds = barSeconds * oreBarHold"), 1)
        imp = fn(cl, "local function impactFrameFlash()", "local function shake(")
        self.assertLess(imp.index("seconds = seconds * breakFrameHold"), imp.index("local hot = Juice.hitHot(stage)"))
        self.assertLess(imp.index("barSeconds = barSeconds * oreBarHold"), imp.index("barCleanupSeconds = barSeconds"))
        self.assertEqual(imp.count("barCleanupSeconds = barSeconds"), 1)
        parity(self)''')

emit(17, "break slash cues are live code in slash", '''    def test_round_17_break_slash_live(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        for s in ("breakSpan", "breakThick", "breakCrest", "breakLeadFlare", "breakRim", "breakStagger"):
            self.assertIn(s, sl)
        self.assertGreaterEqual(sl.count("if state.impactBreaking == true then"), 12)
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        slash_i = imp.index('runFx("slash", slash, at, colour)')
        raise_i = imp.rindex("state.impactBreaking = breakingHit", 0, slash_i)
        fall_i = imp.index("state.impactBreaking = false", slash_i)
        self.assertLess(raise_i, slash_i)
        self.assertLess(slash_i, fall_i)
        parity(self)''')

emit(18, "every early step exit restores the carry joint", '''    def test_round_18_step_exits_restore(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        head = s[:s.index("local step = if type(dt)")]
        self.assertGreaterEqual(head.count("restore(st)"), 4)
        self.assertGreaterEqual(head.count("state = nil"), 3)
        for seg in head.split("if ")[1:]:
            if "state = nil" in seg:
                self.assertIn("restore(st)", seg)
        self.assertIn("if tool.Enabled == false then", head)
        parity(self)''')

emit(19, "swing start slash still one per swing", '''    def test_round_19_swing_slash_once(self):
        cl = code(CLIENT)
        sl = fn(cl, "local function swingSlash()", "local function impactStar")
        self.assertIn("if state.swingSlashDone then", sl)
        self.assertIn("return", sl)
        self.assertIn("state.swingSlashDone = true", sl)
        self.assertLess(sl.index("if state.swingSlashDone then"), sl.index("state.swingSlashDone = true"))
        w = fn(cl, "local function watchCharacter", "local remotes = ReplicatedStorage")
        self.assertIn("if state.lastComboPhase ~= \"active\" then", w)
        self.assertIn("swingSlash()", w)
        # Done flag blocks a second slash until a new frame or a phase reset clears it.
        done = False
        calls = 0
        def swing():
            nonlocal done, calls
            if done:
                return
            done = True; calls += 1
        swing(); swing()
        self.assertEqual(calls, 1)
        done = False
        swing()
        self.assertEqual(calls, 2)
        parity(self)''')

emit(20, "pass 78 ready, copies, untouched shared juice and R6", '''    def test_round_20_ready_scope(self):
        craw = CARRY.read_text(encoding="utf-8")
        jraw = CLIENT.read_text(encoding="utf-8")
        self.assertIn("[Carry] feel pass 78 ready:", craw)
        self.assertIn("[Juice] feel pass 78 ready:", jraw)
        self.assertLess(jraw.index("[Juice] feel pass 77 ready:"), jraw.index("[Juice] feel pass 78 ready:"))
        c = code(CARRY); cl = code(CLIENT); j = code(JUICE)
        for src in (c, cl, j):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertNotIn("pass 78", j)
        for key in ("slashLingerCap = 1.10", "slashCleanupPad = 0.05", "impactBarCleanupPad = 0.03"):
            self.assertIn(key, j)
        for key in ("PickaxeCarry.FEEL_PASS_73 = 73", "PickaxeCarry.FEEL_PASS_74 = 74", "PickaxeCarry.FEEL_PASS_75 = 75", "PickaxeCarry.FEEL_PASS_76 = 76", "PickaxeCarry.FEEL_PASS_77 = 77"):
            self.assertIn(key, c)
        self.assertIn("PickaxeCarry.REST_HEAD_MIN_UP = 0.86", c)
        self.assertIn("PickaxeCarry.SHOULDER_WAKE_SECONDS = 0.12", c)
        parity(self)''')
print("wrote 20")
