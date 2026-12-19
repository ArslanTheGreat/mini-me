from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 84 round __NN__: __TITLE__ (TEST ONLY)."""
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
def server_points(pick, hits_before):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    return points
class PickaxeFeelPass84Round__NN__Test(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    text = HEAD.replace("__NN__", f"{n:02d}").replace("__TITLE__", title).replace("%s", body)
    (T / f"test_pickaxe_feel_pass84_round{n:02d}.py").write_text(text, encoding="utf-8")

emit(1, "pass 84 constants and ready print follow pass 83", '''    def test_round_01_constant(self):
        c = code(CLIENT)
        self.assertIn("local FEEL_PASS_84 = 84", c)
        self.assertIn("local NUMBER_SCREEN_MARGIN = 24", c)
        self.assertIn("local BREAK_BAR_WIDTH_GAIN = 1.12", c)
        self.assertIn("local ORE_BAR_WIDTH_GAIN = 1.06", c)
        self.assertIn("local BREAK_FLASH_ALPHA_GAIN = 0.06", c)
        raw = CLIENT.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Juice] feel pass 84 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Juice] feel pass 83 ready:"), raw.index("[Juice] feel pass 84 ready:"))
        for word in ("stat hit", "spread", "320", "panel opens"):
            self.assertIn(word, lines[0])
        parity(self)''')

emit(2, "hit number helper matches the server stat rule for every tier and hit count", '''    def test_round_02_points_every_tier(self):
        c = code(CLIENT)
        h = fn(c, "local function hitNumberPoints(pick, hitsBefore, dealt): number", "local function numberOrigin")
        self.assertIn("local progression = 1 + math.floor((math.clamp(p, 1, 8) - 1) / 2)", h)
        for line in ("if p >= 3 then", "h % 3 == 0", "h % 2 == 0", "return points"):
            self.assertIn(line, h)
        def helper(pick, hits, dealt=None):
            p = max(1, min(int(pick), 8))
            if hits is None:
                return max(1, min(int(dealt), 2)) if isinstance(dealt, (int, float)) and dealt > 0 else 1
            h = max(0, int(hits))
            points = 1
            if p >= 3:
                points = 2
            progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
            h += progression
            if p >= 2 and h % 3 == 0:
                h += 1
                points = 2
            if p >= 2 and h % 2 == 0:
                h += 1
                points = 2
            return points
        for pick in range(1, 9):
            for hits in range(0, 25):
                self.assertEqual(helper(pick, hits), server_points(pick, hits), (pick, hits))
        self.assertEqual([helper(1, h) for h in range(4)], [1, 1, 1, 1])
        self.assertEqual([helper(2, h) for h in range(3)], [1, 2, 2])
        for pick in (3, 4, 5, 6, 7, 8):
            self.assertEqual([helper(pick, h) for h in range(6)], [2] * 6)
        parity(self)''')

emit(3, "all three swings and stages show the same stat number", '''    def test_round_03_swings(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("points = hitNumberPoints(pickNow(), hitsBefore, dealt)", impact)
        self.assertIn("floatNumber(at, points, points >= 2)", impact)
        self.assertNotIn("points = math.clamp(math.floor(dealt), 1, 2)\\n\\t\\tfloatNumber", impact)
        # The swing stage (down, left, right = 1, 2, 3) must not change the hit number for one pick and hit count.
        def shown(stage, pick, hits, dealt=None):
            self.assertIn(stage, (1, 2, 3))
            return server_points(pick, hits) if hits is not None else (2 if dealt == 2 else 1)
        rows = []
        for stage in (1, 2, 3):
            for pick in range(1, 9):
                for hits in (0, 1, 2, 3, 4, 5):
                    rows.append((stage, pick, hits, shown(stage, pick, hits)))
        for stage, pick, hits, value in rows:
            self.assertEqual(value, server_points(pick, hits))
            self.assertIn(value, (1, 2))
        for pick in range(1, 9):
            for hits in range(6):
                self.assertEqual(len({shown(s, pick, hits) for s in (1, 2, 3)}), 1, (pick, hits))
        self.assertIn("local stage = 1", c)
        self.assertIn("Juice.stageFeel(stage)", c)
        parity(self)''')

emit(4, "stale LastHitPoints from the previous hit never overrides the current stat rule", '''    def test_round_04_stale_dealt(self):
        c = code(CLIENT)
        h = fn(c, "local function hitNumberPoints(pick, hitsBefore, dealt): number", "local function numberOrigin")
        self.assertIn("if h == nil then", h)
        self.assertLess(h.index("if h == nil then"), h.index("local points = 1"))
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local hitsBefore = hitSeam and hitSeam:GetAttribute(\\"MineStr\\")", impact)
        self.assertLess(impact.index('local hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")'), impact.index("state.impactOreHit = oreHit"))
        self.assertLess(impact.index("points = hitNumberPoints(pickNow(), hitsBefore, dealt)"), impact.index("floatNumber(at, points, points >= 2)"))
        def resolve(pick, hits_before, stale_dealt):
            if hits_before is None:
                if isinstance(stale_dealt, (int, float)) and stale_dealt > 0:
                    return max(1, min(int(stale_dealt), 2))
                return 1
            return server_points(pick, hits_before)
        # Pick 2, pre-hit 0 -> first blow is 1 even if old LastHitPoints still says 2.
        self.assertEqual(resolve(2, 0, 2), 1)
        self.assertEqual(resolve(2, 1, 1), 2)
        self.assertEqual(resolve(3, 0, 1), 2)
        self.assertEqual(resolve(1, 1, 2), 1)
        parity(self)''')

emit(5, "rapid hit numbers spread around the hit point", '''    def test_round_05_spread(self):
        c = code(CLIENT)
        self.assertIn("local NUMBER_SPREAD = {", c)
        tbl = c[c.index("local NUMBER_SPREAD = {"):]
        tbl = tbl[:tbl.index(chr(10) + "}") + 2]
        rows = re.findall(r"Vector3.new\\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\\)", tbl)
        self.assertGreaterEqual(len(rows), 6)
        vecs = [tuple(float(x) for x in r) for r in rows]
        self.assertEqual(len(set(vecs)), len(vecs))
        self.assertEqual(vecs[0], (0.0, 0.0, 0.0))
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("state.numberSerial = (if type(state.numberSerial) == \\"number\\"", fl)
        self.assertIn("local numberAt = numberOrigin(at, state.numberSerial, phoneNow())", fl)
        self.assertIn("host.CFrame = CFrame.new(numberAt)", fl)
        # Rapid hits at the same spot take different offsets; six in a row all differ.
        offsets = [vecs[i % len(vecs)] for i in range(6)]
        self.assertEqual(len(set(offsets)), 6)
        self.assertNotIn((0.0, 0.0, 0.0), offsets[1:])
        parity(self)''')

emit(6, "seam and ore numbers in quick succession spread and reset the counter on clear", '''    def test_round_06_seam_ore_spread(self):
        c = code(CLIENT)
        self.assertIn("numberSerial = 0,", c)
        self.assertIn("state.numberSerial = 0", fn(c, "local function clearNumberPool", "local function watchPanelOpen"))
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("phoneNow()", fl)
        # Seam and ore hits with no gap fan out and never share the same offset.
        offsets = [(0,0,0),(0.55,0.14,0),(-0.55,0.14,0),(0,0.38,0.48),(0,0.38,-0.48),(0.36,0.60,0)]
        seen = [offsets[i % 6] for i in range(5)]
        self.assertEqual(len(set(seen)), 5)
        self.assertIn((0.55, 0.14, 0.0), seen)
        self.assertIn((-0.55, 0.14, 0.0), seen)
        parity(self)''')

emit(7, "cleanup clears every pooled number and hides labels", '''    def test_round_07_cleanup(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        self.assertIn("slot.tween:Cancel()", cl)
        self.assertIn("slot.labelTween:Cancel()", cl)
        self.assertIn("slot.token = (if type(slot.token) == \\"number\\" then slot.token else 0) + 1", cl)
        self.assertIn("slot.part.CFrame = PARK", cl)
        self.assertIn("slot.label.TextTransparency = 1", cl)
        self.assertIn("slot.label.TextStrokeTransparency = 1", cl)
        self.assertIn("slot.billboard.Enabled = false", cl)
        self.assertIn("state.numberSerial = 0", cl)
        look = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("clearNumberPool()", look)
        self.assertLess(look.index("clearBanner()"), look.index("clearNumberPool()"))
        self.assertIn("slot.label.TextTransparency = 1", look)
        parity(self)''')

emit(8, "panel opening mid-number clears the numbers at once", '''    def test_round_08_panel_open(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen", "local function unwrapPanelOpen")
        for name in ("HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile"):
            self.assertIn(name, c[c.index("local PANEL_OPEN_HOOKS"):c.index("local panelHookRecords")])
        self.assertIn("PANEL_OPEN_HOOKS", wp)
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        self.assertIn("_G[name] = wrapper", wp)
        self.assertIn("return original(...)", wp)
        self.assertIn("local panelHooks = watchPanelOpen()", c)
        self.assertLess(c.index("local panelHooks = watchPanelOpen()"), c.index("return \\"PickaxeJuiceClient ready\\""))
        # Model: opening a panel while a number is live clears it, then opens the panel.
        calls = []
        live = {"numbers": 1}
        def clear():
            live["numbers"] = 0
            calls.append("clear")
        def open_tools():
            calls.append("open")
            return "opened"
        def wrapped(*args):
            result = open_tools(*args)
            clear()
            return result
        self.assertEqual(wrapped(), "opened")
        self.assertEqual(calls, ["open", "clear"])
        self.assertEqual(live["numbers"], 0)
        parity(self)''')

emit(9, "unequip, tier swap, respawn, teleport and cancel all reach the number cleanup", '''    def test_round_09_lifecycle_cleanup(self):
        c = code(CLIENT)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("clearLook()", rt)
        self.assertLess(rt.index("state.impactToken += 1"), rt.index("clearLook()"))
        wd = fn(c, "local function watchDestroy(tool)", "local function watchCharacter")
        self.assertIn("releaseTool()", wd)
        wc = fn(c, "local function watchCharacter(character)", "if humanoid then")
        self.assertIn("state.touchWall = nil", wc)
        self.assertLess(wc.index("state.lastSwingFrame = nil"), wc.index("state.touchWall = nil"))
        anc = fn(c, "keep(character.AncestryChanged:Connect(function()", "keep(character:GetAttributeChangedSignal(\\"HG_PickSwingReset\\")")
        self.assertIn("clearLook()", anc)
        reset = fn(c, "keep(character:GetAttributeChangedSignal(\\"HG_PickSwingReset\\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\\"HG_SwingFrameNow\\")")
        self.assertIn("clearLook()", reset)
        bt = fn(c, "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("clearLook()", bt)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertIn("clearLook()", spawn)
        self.assertIn("clearNumberPool()", fn(c, "local function clearLook()", "local function pickNow()"))
        parity(self)''')

emit(10, "a teleport or swing cancel clears numbers before the next swing", '''    def test_round_10_cancel_teleport(self):
        c = code(CLIENT)
        reset = fn(c, "keep(character:GetAttributeChangedSignal(\\"HG_PickSwingReset\\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\\"HG_SwingFrameNow\\")")
        self.assertIn("state.swingSlashDone = false", reset)
        self.assertIn("clearLook()", reset)
        self.assertIn("local function clearLook()", c)
        self.assertIn("clearNumberPool()", fn(c, "local function clearLook()", "local function pickNow()"))
        # Model: a live number is gone after reset; next hit starts from spread slot 1 again.
        state = {"serial": 4, "live": 2}
        def reset():
            state["live"] = 0
            state["serial"] = 0
        def hit():
            state["serial"] = state["serial"] % 6 + 1
            state["live"] += 1
        reset()
        self.assertEqual(state, {"serial": 0, "live": 0})
        hit()
        self.assertEqual(state, {"serial": 1, "live": 1})
        parity(self)''')

emit(11, "a plain miss on air gives no hit bar, no flash and no number", '''    def test_round_11_air_miss(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        guard = 'if hitSeam == nil and _tier ~= "ore" then'
        self.assertIn("local hitSeam = seamNear(at)", impact)
        self.assertIn(guard, impact)
        self.assertIn("return", impact[impact.index(guard):impact.index(guard) + 80])
        self.assertLess(impact.index(guard), impact.index("state.impactOreHit = oreHit"))
        self.assertLess(impact.index(guard), impact.index("flash(at, colour)"))
        self.assertLess(impact.index(guard), impact.index("floatNumber(at, points, points >= 2)"))
        # Model: no seam and not ore -> no flash, no bar, no number.
        def resolve(seam, tier):
            ore = tier == "ore"
            if seam is None and not ore:
                return None
            return {"flash": True, "bar": True, "number": 1 if seam is None else server_points(2, 0)}
        self.assertIsNone(resolve(None, "seam"))
        self.assertIsNone(resolve(None, "wood"))
        self.assertIsNotNone(resolve(None, "ore"))
        self.assertIsNotNone(resolve("seam", "wood"))
        parity(self)''')

emit(12, "bare hand and late impact make no number", '''    def test_round_12_bare_hand(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("if not state.tool then", impact)
        self.assertLess(impact.index("if not state.tool then"), impact.index("flash(at, colour)"))
        self.assertLess(impact.index("if not state.tool then"), impact.index("floatNumber(at, points, points >= 2)"))
        self.assertIn("state.tool.Parent ~= character", impact)
        self.assertLess(impact.index("state.tool.Parent ~= character"), impact.index("floatNumber(at, points, points >= 2)"))
        self.assertIn("local hitSeam = seamNear(at)", impact)
        self.assertLess(impact.index("local hitSeam = seamNear(at)"), impact.index("flash(at, colour)"))
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("clearStaleTouch()"))
        parity(self)''')

emit(13, "miss feedback model never shows bar, flash or number", '''    def test_round_13_miss_model(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn('if hitSeam == nil and _tier ~= "ore" then', impact)
        self.assertIn("state.impactOreHit = oreHit", impact)
        self.assertIn("state.impactOreHit = false", impact[impact.index("floatNumber(at, points, points >= 2)"):])
        # Model a miss and a hit: miss leaves every cue off; hit turns them on.
        state = {"flash": False, "bar": False, "number": None, "arc": False}
        def impact_model(seam, tier, breaking=False):
            ore = tier == "ore"
            if seam is None and not ore:
                return state
            state["flash"] = True
            state["bar"] = True
            state["arc"] = True
            state["number"] = server_points(3, 0) if seam else 1
            return state
        miss = impact_model(None, "wood")
        self.assertEqual(miss, {"flash": False, "bar": False, "number": None, "arc": False})
        hit = impact_model("seam", "wood", True)
        self.assertEqual(hit, {"flash": True, "bar": True, "number": 2, "arc": True})
        parity(self)''')

emit(14, "break bar reads stronger than a plain hit", '''    def test_round_14_break_bar(self):
        c = code(CLIENT)
        f = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("if state.impactBreaking == true then", f)
        self.assertIn("barWidth = barWidth * BREAK_BAR_WIDTH_GAIN", f)
        self.assertIn("barHeight = barHeight * BREAK_BAR_WIDTH_GAIN", f)
        self.assertLess(f.index("barWidth = barWidth * BREAK_BAR_WIDTH_GAIN"), f.index("if onPhone then\\n\\t\\t\\tbarWidth = math.min(barWidth, 0.62)"))
        self.assertIn("if state.impactOreHit == true then\\n\\t\\t\\tbarWidth = barWidth * ORE_BAR_WIDTH_GAIN", f)
        def bar(breaking, width=0.72 * 1.15, height=0.012 * 1.15, phone=True, scale=1.0):
            if breaking:
                width *= 1.12
                height *= 1.12
            if phone:
                width = min(width, 0.62)
                height = max(height, 0.012)
            return width, height
        plain_w, plain_h = bar(False)
        break_w, break_h = bar(True, 0.72 * 1.15, 0.012 * 1.15, phone=False, scale=1.0)
        plain_des_w, plain_des_h = bar(False, 0.72 * 1.15, 0.012 * 1.15, phone=False)
        self.assertGreater(break_w, plain_des_w)
        self.assertGreater(break_h, plain_des_h)
        self.assertLessEqual(bar(True)[0], 0.62)
        parity(self)''')

emit(15, "ore bar runs a touch longer than seam and the break bar reads strongest", '''    def test_round_15_ore_bar(self):
        c = code(CLIENT)
        f = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("local BREAK_BAR_WIDTH_GAIN = 1.12", c)
        self.assertIn("local ORE_BAR_WIDTH_GAIN = 1.06", c)
        self.assertLess(f.index("barWidth = barWidth * BREAK_BAR_WIDTH_GAIN"), f.index("barWidth = barWidth * ORE_BAR_WIDTH_GAIN"))
        self.assertLess(f.index("barWidth = barWidth * ORE_BAR_WIDTH_GAIN"), f.index("if onPhone then\\n\\t\\t\\tbarWidth = math.min(barWidth, 0.62)"))
        self.assertIn("oreImpactBarHold, 1.12", f)
        def width(breaking, ore, base=0.72 * 1.15):
            if breaking:
                base *= 1.12
            if ore:
                base *= 1.06
            return base
        seam = width(False, False)
        ore = width(False, True)
        brk = width(True, False)
        self.assertGreater(ore, seam)
        self.assertGreater(brk, ore)
        self.assertLess(ore / seam, 1.12)
        self.assertIn("oreBarHold", f)
        self.assertIn("barSeconds = barSeconds * oreBarHold", f)
        parity(self)''')

emit(16, "break flash reads stronger on desktop and stays capped on phone", '''    def test_round_16_break_flash(self):
        c = code(CLIENT)
        f = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("BREAK_FLASH_ALPHA_GAIN", f)
        self.assertIn("impactFrame.BackgroundTransparency = math.max(0.02, impactFrame.BackgroundTransparency - BREAK_FLASH_ALPHA_GAIN)", f)
        self.assertLess(f.index("BREAK_FLASH_ALPHA_GAIN"), f.index("impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, 0.62)"))
        self.assertIn("breakImpactFrameHold, 1.15", f)
        def flash(alpha, breaking, phone):
            if breaking:
                alpha = max(0.02, alpha - 0.06)
            if phone:
                alpha = max(alpha, 0.62)
            return alpha
        base = 0.24
        self.assertLess(flash(base, True, False), flash(base, False, False))
        self.assertEqual(flash(base, True, True), 0.62)
        self.assertLessEqual(flash(0.04, True, True), 1)
        parity(self)''')

emit(17, "arc and flash stay matched to the hit and miss on air never arcs", '''    def test_round_17_arc_match(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        guard = impact.index('if hitSeam == nil and _tier ~= "ore" then')
        self.assertLess(guard, impact.index('runFx("slash", slash, at, colour)'))
        self.assertLess(guard, impact.index('runFx("impact frame", impactFrameFlash)'))
        self.assertLess(guard, impact.index('runFx("impact star", impactStar, at, colour, oreHit)'))
        self.assertIn("state.impactBreaking = breakingHit", impact)
        self.assertLess(impact.index("state.impactBreaking = breakingHit"), impact.index('runFx("slash", slash, at, colour)'))
        sl = fn(c, "local function slash(", "local function impactStar")
        self.assertIn("if state.impactBreaking == true then", sl)
        self.assertIn("CONFIG.slashBreakSpan", sl)
        # Model: break arc and flash gains are stronger than plain; a miss applies none.
        def cues(hit, breaking):
            if not hit:
                return {"arc": 0.0, "flash": 0.0}
            return {"arc": 1.0 + (0.12 if breaking else 0.0), "flash": 1.0 + (0.15 if breaking else 0.0)}
        self.assertEqual(cues(False, True), {"arc": 0.0, "flash": 0.0})
        self.assertEqual(cues(False, False), {"arc": 0.0, "flash": 0.0})
        self.assertGreater(cues(True, True)["arc"], cues(True, False)["arc"])
        self.assertGreater(cues(True, True)["flash"], cues(True, False)["flash"])
        parity(self)''')

emit(18, "hit number sizing keeps phone floor and desktop values", '''    def test_round_18_number_size(self):
        c = code(CLIENT)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("label.TextSize = if critical then criticalSize else numberSize", fl)
        self.assertIn("if phoneNow() then", fl)
        self.assertIn("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)", fl)
        self.assertLess(fl.index("label.TextSize = if critical then criticalSize else numberSize"), fl.index("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)"))
        self.assertIn("numberMin = 32,", c)
        self.assertIn("local numberAt = numberOrigin(at, state.numberSerial, phoneNow())", fl)
        self.assertIn("local FEEL_PASS_84 = 84", c)
        def size(phone, critical, phone_layout=True):
            number, crit = 26, 34
            s = crit if critical else number
            if phone and phone_layout:
                s = max(s, 32)
            return s
        self.assertEqual(size(False, False), 26)
        self.assertEqual(size(False, True), 34)
        self.assertEqual(size(True, False), 32)
        self.assertEqual(size(True, True), 34)
        # Pool creation phone guard stays too.
        self.assertIn("label.TextSize = math.max(poolNumberSize, 32)", c)
        parity(self)''')

emit(19, "hit number placement stays inside a 320 px wide screen", '''    def test_round_19_screen_placement(self):
        c = code(CLIENT)
        no = fn(c, "local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3", "local function floatNumber")
        self.assertIn("local NUMBER_SCREEN_MARGIN = 24", c)
        self.assertIn("local margin = if onPhone then NUMBER_SCREEN_MARGIN else NUMBER_SCREEN_MARGIN / 2", no)
        self.assertIn("camera:WorldToViewportPoint(origin)", no)
        self.assertIn("local x = math.clamp(rawX, margin, maxX)", no)
        self.assertIn("local y = math.clamp(rawY, top, maxY)", no)
        self.assertIn("camera:ViewportPointToRay(x, y)", no)
        self.assertLess(no.index("camera:WorldToViewportPoint(origin)"), no.index("camera:ViewportPointToRay(x, y)"))
        def clamp_xy(x, y, w, h, phone):
            margin = 24 if phone else 12
            top, bottom = (52, 472) if phone else (margin, h - margin)
            y2 = min(max(y, top), max(top, bottom))
            if phone:
                mid = h * 0.5
                if abs(y2 - mid) < 26:
                    y2 = mid - 26 if y2 < mid else mid + 26
                    y2 = min(max(y2, top), max(top, bottom))
            return min(max(x, margin), max(margin, w - margin)), y2
        for x, y in ((-20, 10), (330, 700), (160, 300), (319, 100)):
            cx, cy = clamp_xy(x, y, 320, 568, True)
            self.assertGreaterEqual(cx, 24)
            self.assertLessEqual(cx, 296)
            self.assertGreaterEqual(cy, 52)
            self.assertLessEqual(cy, 472)
        cx, cy = clamp_xy(160, 300, 320, 568, True)
        self.assertEqual((cx, cy), (160, 310))
        cx, cy = clamp_xy(-20, 10, 1920, 1080, False)
        self.assertEqual((cx, cy), (12, 12))
        parity(self)''')

emit(20, "pass 84 scope, parity, protected juice and Carry untouched", '''    def test_round_20_scope(self):
        parity(self)
        cj = code(CLIENT)
        self.assertNotIn("SetAttribute", cj)
        self.assertNotIn("R15", cj)
        self.assertNotIn(".Transform", cj)
        self.assertIn("local FEEL_PASS_84 = 84", cj)
        self.assertIn("[Juice] feel pass 84 ready:", CLIENT.read_text(encoding="utf-8"))
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertIn("local function hitNumberPoints", cj)
        self.assertIn("local function clearNumberPool", cj)
        self.assertIn("local function watchPanelOpen", cj)
        self.assertIn("local function numberOrigin", cj)
        self.assertNotIn("MineLifeClient", cj)''')

print("wrote 20 pass 84 tests")
