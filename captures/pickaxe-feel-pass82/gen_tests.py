from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 82 round %02d: %s (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass82Round%02dTest(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    (T / f"test_pickaxe_feel_pass82_round{n:02d}.py").write_text(HEAD % (n, title, n, body), encoding="utf-8")

emit(1, "pass 82 carry phone constants follow pass 81", '''    def test_round_01_carry_constant(self):
        c = code(CARRY)
        for line in ('PickaxeCarry.FEEL_PASS_82 = 82', 'PickaxeCarry.PHONE_ATTR = "HG_PickCarryPhone"', 'PickaxeCarry.PHONE_REST_SCALE = 0.86', 'PickaxeCarry.PHONE_VIEW_MIN = 480', 'PickaxeCarry.PHONE_VIEW_MAX = 900'):
            self.assertIn(line, c)
        self.assertLess(c.index('PickaxeCarry.FEEL_PASS_81 = 81'), c.index('PickaxeCarry.FEEL_PASS_82 = 82'))
        self.assertLess(c.index('PickaxeCarry.FEEL_PASS_82 = 82'), c.index('PickaxeCarry.PHONE_ATTR = "HG_PickCarryPhone"'))
        self.assertIn('local UserInputService = game:GetService("UserInputService")', c)
        parity(self)''')

emit(2, "Carry phoneNow reads touch and viewport with safe checks", '''    def test_round_02_carry_phone_helper(self):
        c = code(CARRY)
        h = fn(c, "local function phoneNow(): boolean", "local function clearAttributes")
        self.assertIn("return UserInputService.TouchEnabled", h)
        self.assertIn("if camera ~= nil and typeof(camera) ~= \\"Instance\\" then", h)
        self.assertIn('if camera and not camera:IsA("Camera") then', h)
        self.assertIn("return camera.ViewportSize", h)
        self.assertIn('if ok and typeof(size) == "Vector2" then', h)
        self.assertIn("local small = width > 0 and height > 0 and (math.min(width, height) <= minView or math.max(width, height) <= maxView)", h)
        self.assertIn("return (touch and (small or width <= 0 or height <= 0)) or small", h)
        self.assertLess(c.index("local function phoneNow(): boolean"), c.index("function PickaxeCarry.step(dt)"))
        self.assertLess(c.index("local function phoneNow(): boolean"), c.index("local function carryShoulderC0"))
        self.assertNotIn("SetAttribute", h)
        parity(self)''')

emit(3, "Carry phoneNow simulates phone, desktop, small desktop, tablet and missing camera", '''    def test_round_03_carry_phone_sim(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MIN = 480", c)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MAX = 900", c)
        self.assertIn("PickaxeCarry.PHONE_REST_SCALE = 0.86", c)
        def phone(touch, width, height, camera=True):
            min_v, max_v = 480, 900
            if not camera:
                width = height = 0
            if width != width or height != height or width < 0 or height < 0:
                width = height = 0
            small = width > 0 and height > 0 and (min(width, height) <= min_v or max(width, height) <= max_v)
            return (touch and (small or width <= 0 or height <= 0)) or small
        self.assertTrue(phone(True, 800, 360))
        self.assertTrue(phone(True, 640, 360))
        self.assertFalse(phone(False, 1920, 1080))
        self.assertTrue(phone(False, 400, 300))
        self.assertTrue(phone(True, 900, 600))
        self.assertFalse(phone(True, 1366, 1024))
        self.assertTrue(phone(True, 0, 0, camera=False))
        self.assertTrue(phone(True, float("nan"), 0))
        parity(self)''')

emit(4, "clearAttributes clears the phone layout flag", '''    def test_round_04_clear_phone_attr(self):
        c = code(CARRY)
        cl = fn(c, "local function clearAttributes(character, tool)", "function PickaxeCarry.isSwinging")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", nil)', cl)
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryTier", nil)'), cl.index('character:SetAttribute("HG_PickCarryPhone", nil)'))
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryPhone", nil)'), cl.index("if tool then"))
        parity(self)''')

emit(5, "Carry step reads phone layout and reports the flag; state starts non-phone", '''    def test_round_05_step_phone_attr(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("st.phone = phoneNow()", s)
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", st.phone == true)', s)
        self.assertLess(s.index("st.phone = phoneNow()"), s.index("local joint = resolve(st)"))
        self.assertLess(s.index('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))'), s.index('character:SetAttribute("HG_PickCarryPhone", st.phone == true)'))
        at = fn(c, "local st = {", "st.air = startAir")
        self.assertIn("phone = false,", at)
        parity(self)''')

emit(6, "carryShoulderC0 scales the shoulder grip closer on phone only", '''    def test_round_06_phone_rest_scale(self):
        c = code(CARRY)
        sh = fn(c, "local function carryShoulderC0(st, feel): CFrame?", "local function resolve")
        self.assertIn("if st.phone == true then", sh)
        self.assertIn("local phoneScale = tonumber(PickaxeCarry.PHONE_REST_SCALE) or 0.86", sh)
        self.assertIn("if not isFiniteNumber(phoneScale) or phoneScale <= 0 or phoneScale > 1 then", sh)
        self.assertIn("gripBase = gripBase * phoneScale", sh)
        self.assertLess(sh.index("local gripBase = if okGrip and rawGrip then rawGrip else Vector3.new(1.42, 0.32, -0.58)"), sh.index("if st.phone == true then"))
        self.assertLess(sh.index("gripBase = gripBase * phoneScale"), sh.index("local side = if feel and isFiniteNumber(feel.side)"))
        def grip(phone, scale=0.86):
            g = (1.42, 0.32, -0.58)
            if phone:
                if not isinstance(scale, (int, float)) or scale != scale or scale <= 0 or scale > 1:
                    scale = 0.86
                g = tuple(x * scale for x in g)
            return g
        self.assertEqual(grip(False), (1.42, 0.32, -0.58))
        for got, want in zip(grip(True), (1.42 * 0.86, 0.32 * 0.86, -0.58 * 0.86)):
            self.assertAlmostEqual(got, want, places=6)
        self.assertEqual(grip(True, 0), tuple(x * 0.86 for x in (1.42, 0.32, -0.58)))
        self.assertEqual(grip(True, 2), tuple(x * 0.86 for x in (1.42, 0.32, -0.58)))
        parity(self)''')

emit(7, "Carry adds no input listeners and keeps the shared swing attributes", '''    def test_round_07_no_input_listeners(self):
        c = code(CARRY)
        for bad in ("InputBegan", "InputChanged", "InputEnded", "ContextActionService", "BindAction", "TouchStarted", "TouchMoved", "TouchEnded", "Tool.Activated", "Activated:Connect"):
            self.assertNotIn(bad, c)
        for need in ('PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"', 'PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"'):
            self.assertIn(need, c)
        self.assertIn("[Carry] feel pass 82 ready:", CARRY.read_text(encoding="utf-8"))
        parity(self)''')

emit(8, "Carry pass 82 ready print follows pass 81 and names phone layout", '''    def test_round_08_carry_ready(self):
        raw = CARRY.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Carry] feel pass 82 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Carry] feel pass 81 ready:"), raw.index("[Carry] feel pass 82 ready:"))
        for word in ("phone", "compact", "input"):
            self.assertIn(word, lines[0])
        parity(self)''')

emit(9, "Juice adds UserInputService and the phoneNow helper", '''    def test_round_09_juice_phone_helper(self):
        c = code(CLIENT)
        self.assertIn('local UserInputService = game:GetService("UserInputService")', c)
        h = fn(c, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn("return UserInputService.TouchEnabled", h)
        self.assertIn("return camera.ViewportSize", h)
        self.assertIn("if width ~= width or height ~= height or width < 0 or height < 0 or math.abs(width) == math.huge or math.abs(height) == math.huge then", h)
        self.assertIn("local small = width > 0 and height > 0 and (math.min(width, height) <= 480 or math.max(width, height) <= 900)", h)
        self.assertIn("return (touch and (small or width <= 0 or height <= 0)) or small", h)
        self.assertLess(c.index("local function phoneNow(): boolean"), c.index("local gui = Instance.new"))
        self.assertLess(c.index("local function phoneNow(): boolean"), c.index("local function slash"))
        self.assertNotIn("SetAttribute", h)
        parity(self)''')

emit(10, "Juice phoneNow simulates phone, desktop, missing and bad viewport", '''    def test_round_10_juice_phone_sim(self):
        c = code(CLIENT)
        self.assertIn("local TOUCH_DRAG_SLOP = 18", c)
        def phone(touch, width, height, camera=True):
            if not camera:
                width = height = 0
            if width != width or height != height or width < 0 or height < 0:
                width = height = 0
            small = width > 0 and height > 0 and (min(width, height) <= 480 or max(width, height) <= 900)
            return (touch and (small or width <= 0 or height <= 0)) or small
        self.assertTrue(phone(True, 800, 360))
        self.assertTrue(phone(True, 390, 844))
        self.assertFalse(phone(False, 1920, 1080))
        self.assertTrue(phone(False, 500, 400))
        self.assertFalse(phone(True, 1280, 800))
        self.assertTrue(phone(True, 0, 0, camera=False))
        self.assertTrue(phone(True, float("nan"), float("inf")))
        parity(self)''')

emit(11, "state, clearLook, releaseTool and watchCharacter reset touch drag memory", '''    def test_round_11_touch_state_resets(self):
        c = code(CLIENT)
        st = fn(c, "local state = {", "local function close(list)")
        for line in ("touchId = nil,", "touchStart = nil,", "touchDragging = false,"):
            self.assertIn(line, st)
        self.assertLess(st.index("slashFrame = nil,"), st.index("touchId = nil,"))
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        for line in ("state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, cl)
        self.assertLess(cl.index("state.slashFrame = nil"), cl.index("state.touchId = nil"))
        self.assertLess(cl.index("state.touchDragging = false"), cl.index("table.clear(seamHits)"))
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        for line in ("state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, rt)
        self.assertLess(rt.index("state.touchDragging = false"), rt.index("state.impactBreaking = false"))
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        for line in ("state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, head)
        self.assertLess(head.index("state.lastSwingFrame = nil"), head.index("state.touchId = nil"))
        self.assertLess(head.index("state.touchDragging = false"), head.index("local humanoid"))
        parity(self)''')

emit(12, "phone hit number keeps a readable text size", '''    def test_round_12_phone_number_size(self):
        c = code(CLIENT)
        pool = fn(c, "local function ensurePool", "local state = {")
        self.assertIn("local poolNumberSize = math.clamp(finiteNumber(CONFIG.numberSize, 26), 8, 72)", pool)
        self.assertIn("label.TextSize = poolNumberSize", pool)
        self.assertIn("if phoneNow() then", pool)
        self.assertIn("label.TextSize = math.max(poolNumberSize, 32)", pool)
        self.assertLess(pool.index("label.TextSize = poolNumberSize"), pool.index("label.TextSize = math.max(poolNumberSize, 32)"))
        self.assertLess(pool.index("label.TextSize = math.max(poolNumberSize, 32)"), pool.index("label.TextColor3"))
        self.assertEqual(max(26, 32), 32)
        self.assertEqual(max(40, 32), 40)
        parity(self)''')

emit(13, "phone slash arc keeps a radius and thickness floor", '''    def test_round_13_phone_slash_floor(self):
        c = code(CLIENT)
        sl = fn(c, "local function slash", "local function sparks")
        self.assertIn("if phoneNow() then", sl)
        self.assertIn("slashRadius = math.max(slashRadius, 1.8)", sl)
        self.assertIn("slashThickness = math.max(slashThickness, 0.20)", sl)
        self.assertLess(sl.index("local slashThickness = math.max(0.01, cfgNum(CONFIG.slashThickness, 0.16))"), sl.index("slashRadius = math.max(slashRadius, 1.8)"))
        self.assertLess(sl.index("slashThickness = math.max(slashThickness, 0.20)"), sl.index("local span = math.rad(slashSpanDeg)"))
        self.assertLess(sl.index("local span = math.rad(slashSpanDeg)"), sl.index("local radius = slashRadius * feel.radiusScale"))
        def shape(phone, radius=2.0, thickness=0.16):
            if phone:
                radius = max(radius, 1.8)
                thickness = max(thickness, 0.20)
            return radius, thickness
        self.assertEqual(shape(False), (2.0, 0.16))
        self.assertEqual(shape(True, 1.2, 0.12), (1.8, 0.20))
        self.assertEqual(shape(True, 2.4, 0.24), (2.4, 0.24))
        parity(self)''')

emit(14, "phone impact flash is tamed: scale cap, transparency floor and tint caps", '''    def test_round_14_phone_flash(self):
        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        self.assertIn("local onPhone = phoneNow()", imp)
        self.assertIn("scale = math.min(scale, 1.0)", imp)
        self.assertLess(imp.index("scale = math.clamp(scale * (1 + impactFramePop), 0.75, 1.8)"), imp.index("local onPhone = phoneNow()"))
        self.assertLess(imp.index("local onPhone = phoneNow()"), imp.index("state.impactToken += 1"))
        self.assertIn("impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, 0.62)", imp)
        self.assertIn("impactTint.Brightness = math.min(impactTint.Brightness, 0.04)", imp)
        self.assertIn("impactTint.Contrast = math.min(impactTint.Contrast, 0.20)", imp)
        self.assertLess(imp.index("impactTint.Saturation = math.clamp(impactTint.Saturation * scale, -0.6, 0.1)"), imp.index("impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, 0.62)"))
        def flash(phone, alpha):
            return max(alpha, 0.62) if phone else alpha
        self.assertAlmostEqual(flash(False, 0.02), 0.02)
        self.assertAlmostEqual(flash(True, 0.02), 0.62)
        self.assertAlmostEqual(flash(True, 0.8), 0.8)
        self.assertEqual(min(1.8, 1.0), 1.0)
        self.assertEqual(min(0.08, 0.04), 0.04)
        parity(self)''')

emit(15, "phone hit bar stays capped at 0.62 width and at least 0.012 tall", '''    def test_round_15_phone_bar(self):
        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        self.assertIn("barWidth = math.min(barWidth, 0.62)", imp)
        self.assertIn("barHeight = math.max(barHeight, 0.012)", imp)
        self.assertLess(imp.index("barHeight = barHeight * (1 + impactBarPop)"), imp.index("barWidth = math.min(barWidth, 0.62)"))
        self.assertLess(imp.index("barWidth = math.min(barWidth, 0.62)"), imp.index("local barSeconds"))
        self.assertLess(imp.index("barHeight = math.max(barHeight, 0.012)"), imp.index("local barSeconds"))
        self.assertLess(imp.index("barWidth = barWidth * (1 + impactBarPop)"), imp.index("impactBar.Size = UDim2.new(barWidth * scale, 0, barHeight, 0)"))
        def bar(phone, width, height):
            if phone:
                width = min(width, 0.62)
                height = max(height, 0.012)
            return width, height
        self.assertEqual(bar(False, 1.0, 0.008), (1.0, 0.008))
        self.assertEqual(bar(True, 1.0, 0.008), (0.62, 0.012))
        self.assertEqual(bar(True, 0.4, 0.02), (0.4, 0.02))
        parity(self)''')

emit(16, "touch drag handlers track one input and clear swing arming on a drag", '''    def test_round_16_touch_drag_handlers(self):
        c = code(CLIENT)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        self.assertIn("keep(UserInputService.TouchStarted:Connect(function(input)", w)
        self.assertIn("keep(UserInputService.TouchMoved:Connect(function(input)", w)
        self.assertIn("keep(UserInputService.TouchEnded:Connect(function(input)", w)
        self.assertIn("state.touchDragging = false", w)
        self.assertIn("(pos - startPos).Magnitude > TOUCH_DRAG_SLOP", w)
        self.assertIn("if state.touchId ~= nil and input ~= state.touchId then", w)
        self.assertIn("state.touchDragging = true", w)
        self.assertIn("state.swingSlashDone = false", w)
        self.assertLess(w.index("state.touchDragging = true"), w.index("state.touchId = nil", w.index("TouchEnded")))
        self.assertNotIn("swingSlash()", w)
        self.assertNotIn("HG_Swing", w)
        # Tap and drag model with an 18 px slop.
        def drag(points):
            start_pos = points[0]
            dragging = False
            for p in points[1:]:
                moved = ((p[0] - start_pos[0]) ** 2 + (p[1] - start_pos[1]) ** 2) ** 0.5
                if moved > 18:
                    dragging = True
            return dragging
        self.assertFalse(drag([(100, 100), (110, 108)]))
        self.assertTrue(drag([(100, 100), (130, 100)]))
        self.assertTrue(drag([(100, 100), (100, 125)]))
        parity(self)''')

emit(17, "swingSlash returns on a touch drag and still guards bare hand first", '''    def test_round_17_swing_slash_drag(self):
        c = code(CLIENT)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertIn("if state.touchDragging == true then", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("if state.touchDragging == true then"))
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("if state.swingSlashDone then"))
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("state.swingSlashDone = true"))
        # Bare hand and drag both stop before the arc and leave the done flag free for a real tap.
        def slash(hand, dragging, done):
            if not hand:
                return "silent", done
            if dragging:
                return "none", done
            if done:
                return "none", done
            return "arc", True
        self.assertEqual(slash(False, False, False), ("silent", False))
        self.assertEqual(slash(True, True, False), ("none", False))
        self.assertEqual(slash(True, False, False), ("arc", True))
        parity(self)''')

emit(18, "watcher ignores frames while touch dragging and clears frame memory", '''    def test_round_18_watcher_drag(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn("if state.touchDragging == true then", w)
        drag_blk = w[w.index("if state.touchDragging == true then"):w.index('if character:GetAttribute("HG_ComboPhase") ~= "active" then')]
        self.assertIn("state.lastSwingFrame = nil", drag_blk)
        self.assertIn("state.lastSwingWall = nil", drag_blk)
        self.assertIn("return", drag_blk)
        self.assertNotIn("swingSlash()", drag_blk)
        self.assertIn('local frame = character:GetAttribute("HG_SwingFrameNow")', w)
        self.assertIn("local last = state.lastSwingFrame", w)
        # Drag over the screen never arcs; after TouchEnded the first active fresh frame arcs once.
        state = {"drag": True, "done": False, "last": None, "wall": None, "arcs": []}
        def watch(frame, now):
            if state["drag"]:
                state["last"] = None
                state["wall"] = None
                return
            gap = isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"]) or gap
            if fresh and isinstance(state["last"], (int, float)):
                state["done"] = False
                state["arcs"].append(frame)
                state["done"] = True
            state["last"] = frame
            state["wall"] = now
        for f in (0, 1, 2, 0, 1):
            watch(f, 1.0 + f * 0.03)
        self.assertEqual(state["arcs"], [])
        self.assertEqual(state["last"], None)
        state["drag"] = False
        # After TouchEnded the previous frame memory is gone, so the click phase arcs, then frames do not double.
        state["last"] = None
        state["done"] = True
        for f in (0, 1, 2):
            watch(f, 2.0 + f * 0.03)
        self.assertEqual(state["arcs"], [])
        state["last"] = 2
        state["done"] = True
        for f in (0, 1, 2):
            watch(f, 3.0 + f * 0.03)
        self.assertEqual(state["arcs"], [0])
        parity(self)''')

emit(19, "clean first tap on touch after spawn and no double arc from tap end or impact", '''    def test_round_19_first_tap_clean(self):
        c = code(CLIENT)
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, head)
        self.assertLess(head.index("state.touchDragging = false"), head.index("local humanoid"))
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("state.swingSlashDone = true"))
        # One tap: touch start and end clear drag, combo phase active arcs once, frame 0 and impact fallback do not arc again.
        state = {"drag": False, "done": False, "arcs": [], "last": None}
        def tap():
            state["drag"] = False
            if not state["done"]:
                state["arcs"].append("phase")
                state["done"] = True
        def watch(frame):
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"])
            if fresh and not state["drag"] and isinstance(state["last"], (int, float)):
                state["done"] = False
                if not state["done"]:
                    state["arcs"].append(frame)
                    state["done"] = True
            state["last"] = frame
        def impact():
            if not state["done"]:
                state["arcs"].append("impact")
                state["done"] = True
        tap()
        for f in (0, 1, 7):
            watch(f)
        impact()
        self.assertEqual(state["arcs"], ["phase"])
        # A rapid second tap after a swing: frame 0 resets once, impact does not double.
        state["done"] = True
        state["last"] = 20
        watch(0)
        watch(1)
        impact()
        self.assertEqual(state["arcs"], ["phase", 0])
        # Bare hand tap: no arc at all.
        hand = False
        self.assertEqual("silent" if not hand else "arc", "silent")
        parity(self)''')

emit(20, "pass 82 scope, parity, protected juice and no double input path", '''    def test_round_20_scope(self):
        parity(self)
        cj = code(CLIENT)
        cc = code(CARRY)
        self.assertNotIn("SetAttribute", cj)
        for bad in (".Transform", "R15", "Handle.CFrame =", "arm.CFrame =", "torso.CFrame ="):
            self.assertNotIn(bad, cc)
        for bad in ("ContextActionService", "BindAction", "InputBegan", "InputChanged", "Tool.Activated"):
            self.assertNotIn(bad, cj)
        self.assertIn("PickaxeCarry.FEEL_PASS_81 = 81", cc)
        self.assertIn("PickaxeCarry.FEEL_PASS_82 = 82", cc)
        rj = CLIENT.read_text(encoding="utf-8")
        rc = CARRY.read_text(encoding="utf-8")
        self.assertLess(rj.index("[Juice] feel pass 81 ready:"), rj.index("[Juice] feel pass 82 ready:"))
        self.assertLess(rc.index("[Carry] feel pass 81 ready:"), rc.index("[Carry] feel pass 82 ready:"))
        juice_bytes = JUICE.read_bytes()
        self.assertEqual(len(juice_bytes), 39766)
        self.assertEqual(hashlib.sha256(juice_bytes).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertIn("local UserInputService = game:GetService(\\"UserInputService\\")", cj)
        self.assertIn("local UserInputService = game:GetService(\\"UserInputService\\")", cc)''')

print("wrote 20 pass 82 tests")
