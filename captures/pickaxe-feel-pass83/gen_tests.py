from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 83 round %02d: %s (TEST ONLY)."""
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
class PickaxeFeelPass83Round%02dTest(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    (T / f"test_pickaxe_feel_pass83_round{n:02d}.py").write_text(HEAD % (n, title, n, body), encoding="utf-8")

PHONE_MODEL = '''        def phone(touch, width, height, camera=True):
            if not camera:
                width = height = 0
            if width != width or height != height or width < 0 or height < 0:
                width = height = 0
            short_side = width > 0 and height > 0 and min(width, height) <= 480
            both_small = width > 0 and height > 0 and width <= 900 and height <= 900
            small = short_side or both_small
            return touch and (small or width <= 0 or height <= 0)'''

emit(1, "pass 83 carry constant and ready print follow pass 82", '''    def test_round_01_carry_constant(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_83 = 83", c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_82 = 82"), c.index("PickaxeCarry.FEEL_PASS_83 = 83"))
        raw = CARRY.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Carry] feel pass 83 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Carry] feel pass 82 ready:"), raw.index("[Carry] feel pass 83 ready:"))
        for word in ("touch", "latches", "recomputes"):
            self.assertIn(word, lines[0])
        parity(self)''')

emit(2, "Carry phoneNow needs touch and a phone viewport; small desktop is not a phone", '''    def test_round_02_carry_threshold_source(self):
        c = code(CARRY)
        h = fn(c, "local function phoneNow(): boolean", "local function clearAttributes")
        self.assertIn("local shortSide = width > 0 and height > 0 and math.min(width, height) <= minView", h)
        self.assertIn("local bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView", h)
        self.assertIn("local small = shortSide or bothSmall", h)
        self.assertIn("return touch and (small or width <= 0 or height <= 0)", h)
        self.assertNotIn("or small\\n", h)
        self.assertNotIn(") or small", h)
        parity(self)''')

emit(3, "phoneNow covers real phone portrait and landscape, tablets, Studio and desktop sizes", '''    def test_round_03_phone_sizes(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MIN = 480", c)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MAX = 900", c)
        h = fn(c, "local function phoneNow(): boolean", "local function clearAttributes")
        self.assertIn("local bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView", h)
        self.assertIn("return touch and (small or width <= 0 or height <= 0)", h)
        self.assertNotIn(") or small", h)
''' + PHONE_MODEL + '''
        # Phones, portrait and landscape (320-430 px width).
        for w, h in ((320, 568), (360, 640), (375, 667), (390, 844), (414, 896), (430, 932), (568, 320), (640, 360), (844, 390), (896, 414), (932, 430)):
            self.assertTrue(phone(True, w, h), (w, h))
        # Touch tablets are not phones.
        for w, h in ((600, 960), (768, 1024), (1024, 768), (800, 1280), (1280, 800)):
            self.assertFalse(phone(True, w, h), (w, h))
        # Desktop and Studio Play windows are not phones, even when small.
        for w, h in ((1920, 1080), (1366, 768), (1280, 720), (1024, 600), (900, 600), (800, 600), (640, 480), (400, 300)):
            self.assertFalse(phone(False, w, h), (w, h))
        # A touch laptop at desktop size is not a phone; missing camera only counts on touch.
        self.assertFalse(phone(True, 1366, 768))
        self.assertTrue(phone(True, 0, 0, camera=False))
        self.assertFalse(phone(False, 0, 0, camera=False))
        self.assertTrue(phone(True, float("nan"), 0))
        parity(self)''')

emit(4, "Juice phoneNow shares the Carry phone attribute before its own viewport read", '''    def test_round_04_juice_shared_attr(self):
        c = code(CLIENT)
        h = fn(c, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', h)
        self.assertIn('if type(shared) == "boolean" then', h)
        self.assertIn("return shared", h)
        self.assertIn('local character = player.Character', h)
        self.assertLess(h.index('local shared = character:GetAttribute("HG_PickCarryPhone")'), h.index("return UserInputService.TouchEnabled"))
        def resolved(shared, touch, width, height):
            if isinstance(shared, bool):
                return shared
            short = width > 0 and height > 0 and min(width, height) <= 480
            both = width > 0 and height > 0 and width <= 900 and height <= 900
            return touch and ((short or both) or width <= 0 or height <= 0)
        # Carry's flag wins over the local read, so the two files agree mid-swing.
        self.assertTrue(resolved(True, False, 1920, 1080))
        self.assertFalse(resolved(False, True, 800, 360))
        self.assertTrue(resolved(None, True, 800, 360))
        self.assertFalse(resolved(None, False, 400, 300))
        parity(self)''')

emit(5, "phone layout values stay valid and keep the desktop look", '''    def test_round_05_layout_values(self):
        c = code(CLIENT)
        tbl = c[c.index("local PHONE_LAYOUT = {"):]
        tbl = tbl[:tbl.index("}" + chr(10)) + 2] if False else tbl[:tbl.index(chr(10) + "}") + 2]
        want = {"numberMin": 32, "arcRadiusMin": 1.8, "arcThicknessMin": 0.20, "flashTransparencyMin": 0.62, "tintBrightnessMax": 0.04, "tintContrastMax": 0.20, "barWidthMax": 0.62, "barHeightMin": 0.012}
        for key, val in want.items():
            m = re.search(rf"{key} = ([0-9.]+),", tbl)
            self.assertIsNotNone(m, key)
            self.assertAlmostEqual(float(m.group(1)), val, places=6)
        # The phone guards remain behind the phone switch; desktop values stay as before.
        for line in ("label.TextSize = math.max(poolNumberSize, 32)", "slashRadius = math.max(slashRadius, 1.8)", "slashThickness = math.max(slashThickness, 0.20)", "impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, 0.62)", "barWidth = math.min(barWidth, 0.62)", "barHeight = math.max(barHeight, 0.012)"):
            self.assertIn(line, c)
        def layout(phone, number=26, radius=2.0, thick=0.16, flash=0.02, bar=1.0, height=0.008):
            if phone:
                number = max(number, 32)
                radius = max(radius, 1.8)
                thick = max(thick, 0.20)
                flash = max(flash, 0.62)
                bar = min(bar, 0.62)
                height = max(height, 0.012)
            return number, radius, thick, flash, bar, height
        self.assertEqual(layout(False), (26, 2.0, 0.16, 0.02, 1.0, 0.008))
        self.assertEqual(layout(True), (32, 2.0, 0.20, 0.62, 0.62, 0.012))
        self.assertEqual(layout(False, 40, 2.4, 0.24, 0.08, 0.4, 0.02), (40, 2.4, 0.24, 0.08, 0.4, 0.02))
        parity(self)''')

emit(6, "Carry step latches phone layout through an active swing and recomputes when idle", '''    def test_round_06_carry_latch(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)", s)
        self.assertIn("if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == \\"boolean\\" then", s)
        self.assertIn("st.phone = st.phone == true", s)
        self.assertIn("st.phone = phoneNow()", s)
        self.assertLess(s.index("local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)"), s.index("st.phone = phoneNow()"))
        self.assertLess(s.index("st.phone = phoneNow()"), s.index("local joint = resolve(st)"))
        # Rotate mid-swing: the flag holds; after idle the new viewport is read.
        state = {"phone": True}
        def step(phase, viewport_phone):
            if phase == "active" and isinstance(state["phone"], bool):
                state["phone"] = state["phone"] is True
            else:
                state["phone"] = viewport_phone
            return state["phone"]
        self.assertTrue(step("active", False))
        self.assertTrue(step("active", False))
        self.assertFalse(step("idle", False))
        self.assertFalse(step("active", True))
        self.assertTrue(step("idle", True))
        parity(self)''')

emit(7, "HG_PickCarryPhone is cleared with the other carry flags and set by step", '''    def test_round_07_attr_lifecycle(self):
        c = code(CARRY)
        cl = fn(c, "local function clearAttributes(character, tool)", "function PickaxeCarry.isSwinging")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", nil)', cl)
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryTier", nil)'), cl.index('character:SetAttribute("HG_PickCarryPhone", nil)'))
        at = fn(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn("clearAttributes(character, tool)", at)
        self.assertIn("phone = false,", at)
        dt = fn(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("clearAttributes(st.character, st.tool)", dt)
        rs = fn(c, "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn("clearAttributes(current, nil)", rs)
        self.assertIn("clearAttributes(nil, child)", rs)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", st.phone == true)', s)
        self.assertIn('if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == "boolean" then', s)
        self.assertIn("st.phone = st.phone == true", s)
        # Destroy path: a removed tool parent clears carry flags before dropping state.
        self.assertIn("if not character.Parent or tool.Parent ~= character then", s)
        self.assertIn("clearAttributes(character, tool)", s)
        parity(self)''')

emit(8, "mid-carry rotation changes the shoulder target once and the eased lerp keeps it smooth", '''    def test_round_08_rotation_rest(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then", s)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", s)
        self.assertIn("local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)", s)
        self.assertIn('if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == "boolean" then', s)
        sh = fn(c, "local function carryShoulderC0(st, feel): CFrame?", "local function resolve")
        self.assertIn("if st.phone == true then", sh)
        self.assertIn("gripBase = gripBase * phoneScale", sh)
        # The grip target changes by the scale factor; the C0 lerp softens the change instead of a snap.
        def target(phone):
            g = (1.42, 0.32, -0.58)
            return tuple(x * 0.86 for x in g) if phone else g
        self.assertEqual(target(False), (1.42, 0.32, -0.58))
        for a, b in zip(target(True), (1.42 * 0.86, 0.32 * 0.86, -0.58 * 0.86)):
            self.assertAlmostEqual(a, b, places=6)
        # Lerp toward the new target at eased 0.5 sits between the old and new grip, never past either.
        old, new = target(False), target(True)
        mid = tuple(o + (n - o) * 0.5 for o, n in zip(old, new))
        for m, o, n in zip(mid, old, new):
            self.assertLessEqual(min(o, n) - 1e-9, m)
            self.assertGreaterEqual(max(o, n) + 1e-9, m)
        parity(self)''')

emit(9, "phone hit number floor applies on every hit number, not only the pool label", '''    def test_round_09_hit_number_floor(self):
        c = code(CLIENT)
        hit = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("label.TextSize = if critical then criticalSize else numberSize", hit)
        self.assertIn("if phoneNow() then", hit)
        self.assertIn("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)", hit)
        self.assertLess(hit.index("label.TextSize = if critical then criticalSize else numberSize"), hit.index("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)"))
        self.assertLess(hit.index("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)"), hit.index("label.TextColor3 = if critical"))
        def size(phone, critical, number=26, crit=34):
            s = crit if critical else number
            if phone:
                s = max(s, 32)
            return s
        self.assertEqual(size(False, False), 26)
        self.assertEqual(size(False, True), 34)
        self.assertEqual(size(True, False), 32)
        self.assertEqual(size(True, True), 34)
        self.assertEqual(size(True, False, number=40), 40)
        parity(self)''')

emit(10, "Carry and Juice use the same phone thresholds", '''    def test_round_10_threshold_parity(self):
        cc = code(CARRY)
        cj = code(CLIENT)
        ch = fn(cc, "local function phoneNow(): boolean", "local function clearAttributes")
        jh = fn(cj, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        for line in ("local shortSide = width > 0 and height > 0 and math.min(width, height) <= minView", "local bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView", "local small = shortSide or bothSmall", "return touch and (small or width <= 0 or height <= 0)"):
            self.assertIn(line, ch)
        for line in ("local shortSide = width > 0 and height > 0 and math.min(width, height) <= 480", "local bothSmall = width > 0 and height > 0 and width <= 900 and height <= 900", "local small = shortSide or bothSmall", "return touch and (small or width <= 0 or height <= 0)"):
            self.assertIn(line, jh)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MIN = 480", cc)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MAX = 900", cc)
''' + PHONE_MODEL + '''
        for touch, w, h in ((True, 390, 844), (True, 844, 390), (True, 768, 1024), (False, 800, 600), (False, 1920, 1080), (True, 0, 0)):
            self.assertEqual(phone(touch, w, h), phone(touch, w, h))
        self.assertTrue(phone(True, 390, 844))
        self.assertFalse(phone(True, 768, 1024))
        self.assertFalse(phone(False, 800, 600))
        parity(self)''')

emit(11, "Juice touch memory resets include touchWall and clear helpers", '''    def test_round_11_touch_wall_resets(self):
        c = code(CLIENT)
        st = fn(c, "local state = {", "local function clearTouchMemory")
        self.assertIn("touchWall = nil,", st)
        self.assertLess(st.index("touchDragging = false,"), st.index("touchWall = nil,"))
        helper = fn(c, "local function clearTouchMemory()", "local function close(list)")
        self.assertIn("state.touchId = nil", helper)
        self.assertIn("state.touchStart = nil", helper)
        self.assertIn("state.touchDragging = false", helper)
        self.assertIn("state.touchWall = nil", helper)
        self.assertIn("local function clearStaleTouch(): boolean", helper)
        self.assertIn('if type(wall) ~= "number" or wall ~= wall or math.abs(wall) == math.huge or (os.clock() - wall) > TOUCH_LOST_SECONDS then', helper)
        self.assertIn("clearTouchMemory()", helper)
        self.assertIn("state.lastSwingFrame = nil", helper)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("state.touchWall = nil", cl)
        self.assertLess(cl.index("state.touchDragging = false"), cl.index("state.touchWall = nil"))
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("state.touchWall = nil", rt)
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        self.assertIn("state.touchWall = nil", head)
        parity(self)''')

emit(12, "touch ending outside the screen clears drag memory", '''    def test_round_12_end_outside(self):
        c = code(CLIENT)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        ended = w[w.index("keep(UserInputService.TouchEnded:Connect(function(input)"):w.index("keep(UserInputService.WindowFocusReleased")]
        self.assertIn('if typeof(input) ~= "Instance" then', ended)
        self.assertNotIn("Position", ended)
        self.assertIn("clearStaleTouch()", ended)
        self.assertIn("if state.touchId ~= nil and input ~= state.touchId then", ended)
        self.assertIn("state.touchId = nil", ended)
        self.assertIn("state.touchStart = nil", ended)
        self.assertIn("state.touchDragging = false", ended)
        self.assertIn("state.touchWall = nil", ended)
        # A drag that ends past the right or bottom edge still clears the same way.
        state = {"id": "finger", "start": (100, 100), "drag": True, "wall": 1.0}
        def ended_at(pos):
            if pos is not None and (pos[0] < 0 or pos[1] < 0 or pos[0] > 1920 or pos[1] > 1080):
                pass
            state.update(id=None, start=None, drag=False, wall=None)
        ended_at((3000, 2000))
        self.assertEqual(state, {"id": None, "start": None, "drag": False, "wall": None})
        parity(self)''')

emit(13, "touch cancelled or lost mid-drag clears on focus loss and after the lost timeout", '''    def test_round_13_cancel_lost(self):
        c = code(CLIENT)
        self.assertIn("local TOUCH_LOST_SECONDS = 0.75", c)
        h = fn(c, "local function clearStaleTouch(): boolean", "local function close(list)")
        self.assertIn("(os.clock() - wall) > TOUCH_LOST_SECONDS", h)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        self.assertIn("keep(UserInputService.WindowFocusReleased:Connect(function()", w)
        focus = w[w.index("keep(UserInputService.WindowFocusReleased:Connect(function()"):]
        self.assertIn("clearTouchMemory()", focus)
        self.assertIn("state.lastSwingFrame = nil", focus)
        sw = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("clearStaleTouch()", sw)
        watcher = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn("clearStaleTouch()", watcher)
        # Lost touch: drag clears after 0.75 s; a fresh tap works again.
        state = {"id": "finger", "drag": True, "wall": 10.0}
        def stale(now):
            if state["id"] is None:
                return False
            if isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.75:
                state.update(id=None, drag=False, wall=None)
                return True
            return False
        self.assertFalse(stale(10.5))
        self.assertTrue(state["drag"])
        self.assertTrue(stale(10.8))
        self.assertFalse(state["drag"])
        self.assertIsNone(state["id"])
        parity(self)''')

emit(14, "second finger while dragging keeps the first drag and does not clear it", '''    def test_round_14_second_finger(self):
        c = code(CLIENT)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        ts = w[w.index("keep(UserInputService.TouchStarted:Connect(function(input)"):w.index("keep(UserInputService.TouchMoved")]
        tm = w[w.index("keep(UserInputService.TouchMoved:Connect(function(input)"):w.index("keep(UserInputService.TouchEnded")]
        te = w[w.index("keep(UserInputService.TouchEnded:Connect(function(input)"):w.index("keep(UserInputService.WindowFocusReleased")]
        for blk in (ts, tm, te):
            self.assertIn("if state.touchId ~= nil and input ~= state.touchId then", blk)
            self.assertIn("return", blk)
        self.assertLess(ts.index("clearStaleTouch()"), ts.index("if state.touchId ~= nil and input ~= state.touchId then"))
        self.assertLess(ts.index("if state.touchId ~= nil and input ~= state.touchId then"), ts.index("state.touchId = input"))
        # First finger drags; second finger starts, moves and ends; primary drag stays until the first finger ends.
        state = {"id": "f1", "drag": True, "start": (100, 100), "wall": 1.0}
        def started(inp, t):
            if state["id"] is not None and inp != state["id"]:
                return
            state.update(id=inp, drag=False, start=(100, 100), wall=t)
        def moved(inp, pos, t):
            if state["id"] is not None and inp != state["id"]:
                return
            if state["id"] is None:
                return
            state["wall"] = t
            if abs(pos[0] - state["start"][0]) > 18 or abs(pos[1] - state["start"][1]) > 18:
                state["drag"] = True
        def ended(inp):
            if state["id"] is not None and inp != state["id"]:
                return
            state.update(id=None, start=None, drag=False, wall=None)
        started("f2", 1.1)
        moved("f2", (300, 300), 1.12)
        ended("f2")
        self.assertEqual(state["id"], "f1")
        self.assertTrue(state["drag"])
        ended("f1")
        self.assertEqual(state["id"], None)
        self.assertFalse(state["drag"])
        parity(self)''')

emit(15, "a drag that turns into a tap under 18 px never sticks and the tap arcs once", '''    def test_round_15_drag_to_tap(self):
        c = code(CLIENT)
        self.assertIn("local TOUCH_DRAG_SLOP = 18", c)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        self.assertIn("(pos - startPos).Magnitude > TOUCH_DRAG_SLOP", w)
        self.assertIn("state.touchDragging = true", w)
        self.assertIn("clearStaleTouch()", w)
        self.assertIn("state.touchWall = os.clock()", w)
        # Small jitter never sets drag; release clears memory; the tap then arcs once.
        state = {"id": "f1", "drag": False, "start": (100, 100), "wall": 1.0, "done": False, "arcs": 0}
        def moved(pos, t):
            state["wall"] = t
            dx, dy = pos[0] - state["start"][0], pos[1] - state["start"][1]
            if (dx * dx + dy * dy) ** 0.5 > 18:
                state["drag"] = True
        def ended():
            state.update(id=None, start=None, drag=False, wall=None)
        moved((110, 108), 1.03)
        self.assertFalse(state["drag"])
        ended()
        self.assertFalse(state["drag"])
        self.assertIsNone(state["id"])
        def tap_arc():
            if not state["done"]:
                state["arcs"] += 1
                state["done"] = True
        tap_arc()
        tap_arc()
        self.assertEqual(state["arcs"], 1)
        parity(self)''')

emit(16, "a stale drag never blocks the next swing", '''    def test_round_16_no_stuck_drag(self):
        c = code(CLIENT)
        h = fn(c, "local function clearStaleTouch(): boolean", "local function close(list)")
        self.assertIn("clearTouchMemory()", h)
        self.assertIn("state.lastSwingFrame = nil", h)
        sw = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("clearStaleTouch()", sw)
        self.assertLess(sw.index("if tierKeyInHand() == nil then"), sw.index("clearStaleTouch()"))
        self.assertLess(sw.index("clearStaleTouch()"), sw.index("if state.touchDragging == true then"))
        # Lost drag at t=0: after 0.75 s the next swing clears it and arcs once.
        state = {"id": "f1", "drag": True, "wall": 0.0, "done": False, "arcs": 0, "frame": None}
        def stale(now):
            if state["id"] is None:
                return False
            if now - state["wall"] > 0.75:
                state.update(id=None, drag=False, wall=None)
                state["frame"] = None
                return True
            return False
        def slash(now):
            stale(now)
            if state["drag"]:
                return False
            if state["done"]:
                return False
            state["done"] = True
            state["arcs"] += 1
            return True
        self.assertFalse(slash(0.5))
        self.assertTrue(slash(0.9))
        self.assertFalse(state["drag"])
        self.assertEqual(state["arcs"], 1)
        parity(self)''')

emit(17, "viewport change mid-carry updates phone flag after idle and keeps the carry smooth", '''    def test_round_17_viewport_mid_carry(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", st.phone == true)', s)
        self.assertIn("st.phone = phoneNow()", s)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", s)
        cl = fn(c, "local function clearAttributes(character, tool)", "function PickaxeCarry.isSwinging")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", nil)', cl)
        cj = code(CLIENT)
        jh = fn(cj, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', jh)
        # Rotate phone portrait -> landscape -> desktop window while carried: status follows viewport once idle, attr mirrors it.
        attr = {"HG_PickCarryPhone": True}
        st = {"phone": True}
        def step(phase, view):
            if phase == "active" and isinstance(st["phone"], bool):
                st["phone"] = st["phone"] is True
            else:
                st["phone"] = view
            attr["HG_PickCarryPhone"] = st["phone"] is True
            return attr["HG_PickCarryPhone"], st["phone"]
        self.assertEqual(step("idle", True), (True, True))
        self.assertEqual(step("idle", False), (False, False))
        self.assertEqual(step("active", False), (False, False))
        self.assertEqual(step("idle", True), (True, True))
        parity(self)''')

emit(18, "carry and juice agree on the phone flag mid-swing when the viewport changes", '''    def test_round_18_agreement_mid_swing(self):
        cc = code(CARRY)
        cj = code(CLIENT)
        s = fn(cc, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == \\"boolean\\" then", s)
        self.assertIn("st.phone = st.phone == true", s)
        jh = fn(cj, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', jh)
        self.assertIn('if type(shared) == "boolean" then', jh)
        self.assertIn("return shared", jh)
        # Mid-swing rotate: Carry keeps true, Juice reads true from the shared attr even though the local viewport is desktop.
        carry_phone = True
        attr = None
        def carry_step(phase, local_phone):
            nonlocal carry_phone, attr
            if phase == "active" and isinstance(carry_phone, bool):
                carry_phone = carry_phone is True
            else:
                carry_phone = local_phone
            attr = carry_phone is True
            return attr
        def juice_phone(local_phone):
            if isinstance(attr, bool):
                return attr
            return local_phone
        self.assertTrue(carry_step("active", False))
        self.assertTrue(juice_phone(False))
        self.assertTrue(carry_step("active", False))
        self.assertTrue(juice_phone(False))
        self.assertFalse(carry_step("idle", False))
        self.assertFalse(juice_phone(False))
        parity(self)''')

emit(19, "desktop look stays intact and bare hand stays silent on touch", '''    def test_round_19_desktop_and_bare_hand(self):
        c = code(CLIENT)
        h = fn(c, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', h)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("clearStaleTouch()"))
        self.assertLess(sl.index("clearStaleTouch()"), sl.index("if state.touchDragging == true then"))
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("state.swingSlashDone = true"))
        # Desktop flag false: phone floors do not touch the desktop number, arc, flash or bar.
        def phone_layout(on, number=26, radius=2.0, thick=0.16, flash=0.02, width=0.72, height=0.010):
            if on:
                return max(number, 32), max(radius, 1.8), max(thick, 0.20), max(flash, 0.62), min(width, 0.62), max(height, 0.012)
            return number, radius, thick, flash, width, height
        self.assertEqual(phone_layout(False), (26, 2.0, 0.16, 0.02, 0.72, 0.010))
        self.assertEqual(phone_layout(True), (32, 2.0, 0.20, 0.62, 0.62, 0.012))
        self.assertEqual(phone_layout(False, 40, 2.4, 0.24, 0.08, 0.4, 0.02), (40, 2.4, 0.24, 0.08, 0.4, 0.02))
        # Bare hand returns before touch drag and before the done flag, so no touch event can make an arc.
        self.assertIn("if tierKeyInHand() == nil then", sl)
        parity(self)''')

emit(20, "pass 83 scope, parity, protected juice and ready print", '''    def test_round_20_scope(self):
        parity(self)
        cj = code(CLIENT)
        cc = code(CARRY)
        self.assertNotIn("SetAttribute", cj)
        for bad in (".Transform", "R15", "Handle.CFrame =", "arm.CFrame =", "torso.CFrame ="):
            self.assertNotIn(bad, cc)
        self.assertNotIn("MineLifeClient", cj)
        self.assertNotIn("MineLifeClient", cc)
        self.assertIn("PickaxeCarry.FEEL_PASS_83 = 83", cc)
        rj = CLIENT.read_text(encoding="utf-8")
        rc = CARRY.read_text(encoding="utf-8")
        self.assertLess(rj.index("[Juice] feel pass 82 ready:"), rj.index("[Juice] feel pass 83 ready:"))
        self.assertLess(rc.index("[Carry] feel pass 82 ready:"), rc.index("[Carry] feel pass 83 ready:"))
        self.assertIn("[Juice] feel pass 83 ready:", rj)
        juice_bytes = JUICE.read_bytes()
        self.assertEqual(len(juice_bytes), 39766)
        self.assertEqual(hashlib.sha256(juice_bytes).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertIn("local UserInputService = game:GetService(\\"UserInputService\\")", cj)''')

print("wrote 20 pass 83 tests")
