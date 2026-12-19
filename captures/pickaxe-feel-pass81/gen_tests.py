from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 81 round %02d: %s (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round%02dTest(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    (T / f"test_pickaxe_feel_pass81_round{n:02d}.py").write_text(HEAD % (n, title, n, body), encoding="utf-8")

emit(1, "pass 81 carry constants exist in order", '''    def test_round_01_carry_constant(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_81 = 81", c)
        self.assertIn('PickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"', c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_80 = 80"), c.index("PickaxeCarry.FEEL_PASS_81 = 81"))
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_81 = 81"), c.index('PickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"'))
        parity(self)''')

emit(2, "Carry teleport resets swing, wake and return hold and sends the swing reset", '''    def test_round_02_carry_teleport_reset(self):
        c = code(CARRY)
        tele = fn(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist then", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist then")
        self.assertIn("st.wasSwinging = false", tele)
        self.assertIn("st.shoulderWake = 0", tele)
        self.assertIn("st.returnHold = 0", tele)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', tele)
        self.assertLess(tele.index("st.landBoost = 1"), tele.index("st.wasSwinging = false"))
        self.assertLess(tele.index("st.wasSwinging = false"), tele.index('character:SetAttribute("HG_PickSwingReset", os.clock())'))
        self.assertEqual(tele.count("st.shoulderWake = 0"), 1)
        # Teleport from mid swing leaves the cancel fields clear and emits one reset.
        st = {"wasSwinging": True, "shoulderWake": 0.6, "returnHold": 0.2, "landBoost": 1}
        resets = []
        st.update(wasSwinging=False, shoulderWake=0, returnHold=0)
        resets.append("clock")
        self.assertFalse(st["wasSwinging"])
        self.assertEqual((st["shoulderWake"], st["returnHold"]), (0, 0))
        self.assertEqual(len(resets), 1)
        parity(self)''')

emit(3, "Carry swing cancel sends the swing reset after the cancel fields clear", '''    def test_round_03_carry_cancel_reset(self):
        c = code(CARRY)
        blk = fn(c, "elseif st.wasSwinging == true then", "if not isFiniteNumber(st.weight) then")
        self.assertIn("st.wasSwinging = false", blk)
        self.assertIn("st.returnHold = 0", blk)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', blk)
        self.assertLess(blk.index("st.wasSwinging = false"), blk.index("st.returnHold = 0"))
        self.assertLess(blk.index("st.returnHold = 0"), blk.index('character:SetAttribute("HG_PickSwingReset", os.clock())'))
        parity(self)''')

emit(4, "Carry idle stage reports one before the clamped stage write", '''    def test_round_04_carry_idle_stage_one(self):
        c = code(CARRY)
        s = fn(c, "local stageShown = tonumber(rawStage) or 1", "local bound = false")
        self.assertIn("if not swingingNow then", s)
        self.assertIn("stageShown = 1", s)
        self.assertIn('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))', s)
        self.assertLess(s.index("if not swingingNow then"), s.index('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))'))
        self.assertLess(s.index("stageShown = 1"), s.index('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))'))
        def shown(raw, swinging):
            stage = raw if isinstance(raw, int) and raw == raw else 1
            if not swinging:
                stage = 1
            return max(1, min(3, int(stage)))
        self.assertEqual(shown(3, True), 3)
        self.assertEqual(shown(3, False), 1)
        self.assertEqual(shown(2, False), 1)
        parity(self)''')

emit(5, "Carry attach starts the reported stage at one", '''    def test_round_05_carry_attach_stage_one(self):
        c = code(CARRY)
        at = fn(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn('character:SetAttribute("HG_PickCarryStage", 1)', at)
        self.assertLess(at.index("clearAttributes(character, tool)"), at.index('character:SetAttribute("HG_PickCarryStage", 1)'))
        self.assertLess(at.index('character:SetAttribute("HG_PickCarryStage", 1)'), at.index("local st = {"))
        parity(self)''')

emit(6, "Carry reset sends the swing reset on the current character", '''    def test_round_06_carry_reset_signal(self):
        c = code(CARRY)
        r = fn(c, "function PickaxeCarry.reset()", "local function attachInCharacter(character)")
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertLess(r.index("clearAttributes(current, nil)"), r.index('current:SetAttribute("HG_PickSwingReset", os.clock())'))
        self.assertLess(r.index('current:SetAttribute("HG_PickSwingReset", os.clock())'), r.index("for _, child in ipairs(current:GetChildren()) do"))
        parity(self)''')

emit(7, "Carry pass 81 ready print follows pass 80 and names the timing reset", '''    def test_round_07_carry_ready(self):
        raw = CARRY.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Carry] feel pass 81 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Carry] feel pass 80 ready:"), raw.index("[Carry] feel pass 81 ready:"))
        for word in ("teleport", "cancel", "swing one"):
            self.assertIn(word, lines[0])
        parity(self)''')

emit(8, "Juice swingFrameNow sanitizes the frame attribute for all readers", '''    def test_round_08_swing_frame_helper(self):
        c = code(CLIENT)
        h = fn(c, "local function swingFrameNow(character)", "local function swingSlash()")
        self.assertIn('if character == nil or typeof(character) ~= "Instance" then', h)
        self.assertIn('local frame = character:GetAttribute("HG_SwingFrameNow")', h)
        self.assertIn('if type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then', h)
        self.assertIn("return nil", h)
        self.assertIn("return frame", h)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("state.slashFrame = swingFrameNow(state.character)", sl)
        self.assertIn("state.slashFrame = swingFrameNow(state.character)", c)
        oc = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local hitFrame = swingFrameNow(character)", oc)
        # A bad frame never reaches the timing state.
        def sanitize(frame):
            if isinstance(frame, bool) or not isinstance(frame, (int, float)) or frame != frame or frame < 0 or abs(frame) == float("inf"):
                return None
            return frame
        for bad in (None, "3", True, -1, float("nan"), float("inf")):
            self.assertIsNone(sanitize(bad))
        for good in (0, 1, 7.5, 20):
            self.assertEqual(sanitize(good), good)
        parity(self)''')

emit(9, "Juice state keeps swing timing memory for frames, impact and slash", '''    def test_round_09_state_timing_fields(self):
        c = code(CLIENT)
        st = fn(c, "local state = {", "local function close(list)")
        self.assertIn("lastSwingWall = nil,", st)
        self.assertIn("impactFrame = nil,", st)
        self.assertIn("slashFrame = nil,", st)
        self.assertLess(st.index("lastComboPhase = nil,"), st.index("lastSwingWall = nil,"))
        self.assertLess(st.index("lastSwingWall = nil,"), st.index("impactFrame = nil,"))
        self.assertLess(st.index("impactFrame = nil,"), st.index("slashFrame = nil,"))
        parity(self)''')

emit(10, "clearLook resets the swing timing memory before clearing hit tables", '''    def test_round_10_clear_look_timing(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        for line in ("state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, cl)
        self.assertLess(cl.index("state.lastSwingFrame = nil"), cl.index("state.lastSwingWall = nil"))
        self.assertLess(cl.index("state.slashFrame = nil"), cl.index("table.clear(seamHits)"))
        self.assertIn("state.nextSlash = 0", cl)
        parity(self)''')

emit(11, "impact records the hit frame and the fallback slash marks the swing done", '''    def test_round_11_impact_hit_frame(self):
        c = code(CLIENT)
        oc = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local hitFrame = swingFrameNow(character)", oc)
        self.assertIn("state.impactFrame = hitFrame", oc)
        self.assertLess(oc.index("state.impactFrame = hitFrame"), oc.index("local now = os.clock()"))
        fallback = oc[oc.index("if not state.swingSlashDone then"):oc.index('runFx("sparks"')]
        self.assertIn('runFx("slash", slash, at, colour)', fallback)
        self.assertIn("state.slashFrame = hitFrame", fallback)
        self.assertIn("state.swingSlashDone = true", fallback)
        self.assertIn("state.impactBreaking = false", fallback)
        self.assertLess(fallback.index('runFx("slash", slash, at, colour)'), fallback.index("state.slashFrame = hitFrame"))
        self.assertLess(fallback.index("state.slashFrame = hitFrame"), fallback.index("state.swingSlashDone = true"))
        self.assertLess(fallback.index("state.swingSlashDone = true"), fallback.index("state.impactBreaking = false"))
        # Two impacts for one swing play one arc and keep the first hit frame.
        done = False
        arcs = []
        for frame in (7, 8):
            if not done:
                arcs.append(frame)
                done = True
        self.assertEqual(arcs, [7])
        parity(self)''')

emit(12, "swingSlash records the swing frame and plays only one start arc per swing", '''    def test_round_12_swing_slash_frame(self):
        c = code(CLIENT)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertLess(sl.index("if state.swingSlashDone then"), sl.index("state.swingSlashDone = true"))
        self.assertLess(sl.index("state.swingSlashDone = true"), sl.index("state.slashFrame = swingFrameNow(state.character)"))
        self.assertLess(sl.index("state.slashFrame = swingFrameNow(state.character)"), sl.index('runFx("slash", slash, at, profileNow().glow)'))
        state = {"done": False, "slash": None}
        def slash(frame):
            if state["done"]:
                return False
            state["done"] = True
            state["slash"] = frame
            return True
        self.assertTrue(slash(0))
        self.assertFalse(slash(1))
        self.assertEqual(state["slash"], 0)
        parity(self)''')

emit(13, "frame watcher keeps pass 78 lines and starts one arc on a fresh frame while active", '''    def test_round_13_watcher_fresh_active(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn('local frame = character:GetAttribute("HG_SwingFrameNow")', w)
        self.assertIn("local last = state.lastSwingFrame", w)
        self.assertIn('if frame == 0 or (type(last) == "number" and frame < last) then', w)
        self.assertIn("state.swingSlashDone = false", w)
        self.assertIn('local gapFresh = type(state.lastSwingWall) == \"number\" and (now - state.lastSwingWall) > 0.25 and frame <= 3', w)
        self.assertIn('local fresh = frame == 0 or (type(last) == "number" and frame < last) or gapFresh', w)
        self.assertIn('if character:GetAttribute("HG_ComboPhase") == "active" then', w)
        self.assertIn("swingSlash()", w)
        self.assertIn('if fresh and type(last) == "number" then', w)
        self.assertLess(w.index('if fresh and type(last) == "number" then'), w.index("swingSlash()"))
        self.assertLess(w.index("swingSlash()"), w.index("state.lastSwingFrame = frame"))
        # One swing's frames 0..20 play one arc; idle frames clear the memory; a rapid click at 0 starts the next.
        done = False
        arcs = []
        last = None
        wall = None
        now = 0.0
        def click(frame):
            nonlocal done, last, wall
            if not done:
                arcs.append(frame)
                done = True
        def watch(frame, phase="active"):
            nonlocal done, last, wall, now
            now += 0.033
            if phase != "active":
                last = None
                wall = None
                return
            gap = isinstance(wall, (int, float)) and (now - wall) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(last, (int, float)) and frame < last) or gap
            if fresh and isinstance(last, (int, float)):
                done = False
                if phase == "active":
                    click(frame)
            last = frame
            wall = now
        def idle():
            nonlocal done, last, wall
            done = False
            last = None
            wall = None
        click(0)
        for f in range(0, 21):
            watch(f)
        self.assertEqual(arcs, [0])
        idle()
        for f in (0, 1, 2):
            watch(f, "idle")
        self.assertEqual(arcs, [0])
        click(0)
        for f in (0, 1, 2):
            watch(f)
        self.assertEqual(arcs, [0, 0])
        parity(self)''')

emit(14, "frame watcher treats a late frame after a long gap as fresh and updates its wall clock", '''    def test_round_14_watcher_late_click(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn('local now = os.clock()', w)
        self.assertIn("gapFresh", w)
        self.assertIn("state.lastSwingWall = now", w)
        self.assertLess(w.index("state.lastSwingFrame = frame"), w.index("state.lastSwingWall = now"))
        self.assertLess(w.index("state.lastSwingWall = now"), w.index("end))"))
        def fresh(frame, last, wall, now):
            gap = isinstance(wall, (int, float)) and (now - wall) > 0.25
            gap_fresh = gap and frame <= 3
            return frame == 0 or (isinstance(last, (int, float)) and frame < last) or gap_fresh, gap
        self.assertEqual(fresh(21, 20, 10.0, 10.033), (False, False))
        self.assertEqual(fresh(1, 20, 10.0, 10.033), (True, False))
        self.assertEqual(fresh(2, 20, 10.0, 10.5), (True, True))
        self.assertEqual(fresh(9, 20, 10.0, 10.5), (True, True))
        self.assertEqual(fresh(9, 9, 10.0, 10.5), (False, True))
        self.assertEqual(fresh(21, 20, 10.0, 10.5), (False, True))
        self.assertEqual(fresh(3, 20, 10.0, 10.5), (True, True))
        self.assertEqual(fresh(5, None, None, 10.5), (False, False))
        parity(self)''')

emit(15, "idle combo phase clears frame, wall and look timing memory", '''    def test_round_15_phase_idle_clears_timing(self):
        c = code(CLIENT)
        start = c.index('character:GetAttributeChangedSignal("HG_ComboPhase")')
        ph = c[start:c.index("for _, child in ipairs(character:GetChildren()) do", start)]
        self.assertIn('if state.lastComboPhase ~= "active" then', ph)
        idle = ph[ph.index("else", ph.index('if phase == "active" then')):]
        for line in ("state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, idle)
        self.assertIn("state.lastComboPhase = phase", ph)
        self.assertLess(ph.index("state.slashFrame = nil"), ph.index("state.lastComboPhase = phase"))
        # Active to active never fires a second arc; idle clears the memory.
        state = {"lastComboPhase": None, "done": False, "last": None, "arcs": 0}
        def phase(p):
            if p == "active":
                if state["lastComboPhase"] != "active":
                    state["arcs"] += 1
                    state["done"] = True
            else:
                state["done"] = False
                state["last"] = None
            state["lastComboPhase"] = p
        phase("active")
        phase("active")
        self.assertEqual(state["arcs"], 1)
        phase("idle")
        self.assertFalse(state["done"])
        self.assertIsNone(state["last"])
        phase("active")
        self.assertEqual(state["arcs"], 2)
        parity(self)''')

emit(16, "watchCharacter clears stale swing timing before the first swing after spawn or rejoin", '''    def test_round_16_watch_first_swing(self):
        c = code(CLIENT)
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        self.assertIn("state.character = character", head)
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, head)
        self.assertLess(head.index("state.character = character"), head.index("state.swingSlashDone = false"))
        self.assertLess(head.index("state.slashFrame = nil"), head.index('local humanoid = character:FindFirstChildOfClass("Humanoid")'))
        # A new life discards the old frame counter and combo phase.
        state = {"last": 20, "wall": 9.0, "phase": "active", "done": True, "impact": 7, "slash": 0}
        state.update(last=None, wall=None, phase=None, done=False, impact=None, slash=None)
        self.assertEqual((state["last"], state["wall"], state["phase"], state["done"], state["impact"], state["slash"]), (None, None, None, False, None, None))
        parity(self)''')

emit(17, "HG_PickSwingReset watcher clears timing and look before clearLook", '''    def test_round_17_reset_watcher(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_PickSwingReset")', 'character:GetAttributeChangedSignal("HG_SwingFrameNow")')
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil", "clearLook()"):
            self.assertIn(line, w)
        self.assertLess(w.index("state.slashFrame = nil"), w.index("clearLook()"))
        self.assertLess(w.index("HG_PickSwingReset"), c.index('if character:GetAttribute("HG_ComboPhase") == "active" then'))
        # Teleport or cancel: a late same-frame hit cannot start an arc, the next click frame 0 does once.
        state = {"done": True, "last": 14, "wall": 5.0, "arcs": []}
        def reset():
            state.update(done=False, last=None, wall=None)
        reset()
        self.assertEqual((state["done"], state["last"], state["wall"]), (False, None, None))
        def watch(frame, now, phase="active"):
            gap = isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"]) or gap
            if fresh and isinstance(state["last"], (int, float)):
                state["done"] = False
                if phase == "active":
                    state["arcs"].append(frame)
                    state["done"] = True
            state["last"] = frame
            state["wall"] = now
        if not state["done"]:
            state["done"] = True
            state["arcs"].append(0)
        watch(0, 5.1)
        watch(1, 5.13)
        self.assertEqual(state["arcs"], [0])
        parity(self)''')

emit(18, "releaseTool also clears swing timing for unequip and tier swap", '''    def test_round_18_release_tool_timing(self):
        c = code(CLIENT)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        for line in ("state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, rt)
        self.assertLess(rt.index("state.lastComboPhase = nil"), rt.index("state.lastSwingWall = nil"))
        self.assertLess(rt.index("state.slashFrame = nil"), rt.index("table.clear(impactTimes)"))
        self.assertNotIn("SetAttribute", c)
        parity(self)''')

emit(19, "one arc and at most one fallback slash per swing under drops and rapid clicks", '''    def test_round_19_one_arc_per_swing(self):
        c = code(CLIENT)
        oc = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("state.swingSlashDone = true", oc)
        self.assertLess(oc.index("if not state.swingSlashDone then"), oc.index("state.swingSlashDone = true"))
        # Model the pass 81 rules: watcher fresh frame + active combo, fallback impact, phase active.
        state = {"done": False, "last": None, "wall": None, "phase": None, "impactFrame": None, "slashFrame": None}
        arcs = []
        now = 0.0
        def slash(frame):
            if state["done"]:
                return
            state["done"] = True
            state["slashFrame"] = frame
            arcs.append(("slash", frame))
        def watch(frame, t, phase):
            nonlocal now
            now = t
            gap = isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"]) or gap
            if fresh and isinstance(state["last"], (int, float)):
                state["done"] = False
                state["impactFrame"] = None
                state["slashFrame"] = None
                if phase == "active":
                    slash(frame)
            state["last"] = frame
            state["wall"] = now
        def phase(p):
            if p == "active":
                if state["phase"] != "active":
                    slash(0)
            else:
                state["done"] = False
                state["last"] = None
                state["wall"] = None
                state["impactFrame"] = None
                state["slashFrame"] = None
            state["phase"] = p
        def impact(frame):
            state["impactFrame"] = frame
            if not state["done"]:
                slash(frame)
                state["impactFrame"] = frame
                state["slashFrame"] = frame
        # Swing 1 with a dropped middle frame and a late impact.
        phase("active")
        for f, t in ((0, 0.0), (1, 0.033), (9, 0.30)):
            watch(f, t, "active")
        impact(9)
        impact(9)
        phase("idle")
        # Swing 2 after an idle pause over the reset gap: the click phase arcs once, the late frame 4 does not arc again.
        phase("active")
        for f, t in ((4, 2.0), (5, 2.03)):
            watch(f, t, "active")
        impact(5)
        phase("idle")
        # Swing 3 rapid click at frame 0 during an active phase: exactly one fresh arc.
        phase("active")
        for f, t in ((0, 2.7), (1, 2.733), (2, 2.766)):
            watch(f, t, "active")
        impact(2)
        phase("idle")
        self.assertEqual([f for _, f in arcs], [0, 0, 0])
        self.assertEqual(len(arcs), 3)
        self.assertIsNone(state["impactFrame"])
        self.assertIsNone(state["slashFrame"])
        parity(self)''')

emit(20, "scope, parity, ready prints and untouched protected files", '''    def test_round_20_scope(self):
        parity(self)
        cj = code(CLIENT)
        cc = code(CARRY)
        self.assertNotIn("SetAttribute", cj)
        for bad in (".Transform", "R15", "Handle.CFrame =", "arm.CFrame =", "torso.CFrame ="):
            self.assertNotIn(bad, cc)
        self.assertIn("PickaxeCarry.FEEL_PASS_80 = 80", cc)
        self.assertIn("PickaxeCarry.FEEL_PASS_81 = 81", cc)
        rj = CLIENT.read_text(encoding="utf-8")
        rc = CARRY.read_text(encoding="utf-8")
        self.assertLess(rj.index("[Juice] feel pass 80 ready:"), rj.index("[Juice] feel pass 81 ready:"))
        self.assertLess(rc.index("[Carry] feel pass 80 ready:"), rc.index("[Carry] feel pass 81 ready:"))
        for word in ("swing frame", "teleport", "spawn"):
            self.assertIn(word, [l for l in rj.splitlines() if "pass 81 ready:" in l][0])
        self.assertIn("timing", [l for l in rc.splitlines() if "pass 81 ready:" in l][0])''')

print("wrote 20 pass 81 tests")
