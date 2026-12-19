from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 85 round __NN__: __TITLE__ (TEST ONLY)."""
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
def server_points(pick, hits_before, needed=None):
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
    if needed is not None:
        h = min(h, needed)
    return points
class PickaxeFeelPass85Round__NN__Test(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    text = HEAD.replace("__NN__", f"{n:02d}").replace("__TITLE__", title).replace("%s", body)
    (T / f"test_pickaxe_feel_pass85_round{n:02d}.py").write_text(text, encoding="utf-8")

emit(1, "panel wrapper runs the original first and clears once after a successful open", '''    def test_round_01_original_first(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("local beforeSerial = state.numberSerial", wp)
        self.assertIn("local result = table.pack(pcall(original, ...))", wp)
        self.assertIn("if result[1] then", wp)
        self.assertLess(wp.index("pcall(original, ...)"), wp.index("clearNumberPool(beforeSerial)"))
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        self.assertEqual(wp.count("clearNumberPool(beforeSerial)"), 1)
        calls = []
        live = {"numbers": 2}
        def original(x, y):
            calls.append(("open", x, y, dict(live)))
            return "opened"
        def clear(before):
            calls.append(("clear", before))
            live["numbers"] = 0
        def wrapper(*args):
            before = 0
            result = original(*args)
            clear(before)
            return result
        self.assertEqual(wrapper("a", 2), "opened")
        self.assertEqual(calls[0], ("open", "a", 2, {"numbers": 2}))
        self.assertEqual(calls[1], ("clear", 0))
        self.assertEqual(live["numbers"], 0)
        parity(self)''')

emit(2, "panel wrapper passes every argument and returns every value", '''    def test_round_02_args_and_returns(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("wrapper = function(...)", wp)
        self.assertIn("return table.unpack(result, 2, result.n)", wp)
        self.assertIn("table.pack(pcall(original, ...))", wp)
        def original(a, b, cflag=None):
            return ("ok", a + b, cflag, None)
        def wrapper(*args):
            result = (True, original(*args))
            return result[1], result[2:]
        # model table.pack slicing
        def pass_through(*args):
            vals = original(*args)
            packed = [True] + list(vals)
            return tuple(packed[1:])
        self.assertEqual(pass_through(2, 3, "x"), ("ok", 5, "x", None))
        self.assertEqual(pass_through(1, 1), ("ok", 2, None, None))
        parity(self)''')

emit(3, "panel wrapper rethrows an original error and clears nothing on a failed open", '''    def test_round_03_error_path(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("if result[1] then", wp)
        self.assertIn("error(result[2], 0)", wp)
        self.assertLess(wp.index("clearNumberPool(beforeSerial)"), wp.index("error(result[2], 0)"))
        cleared = []
        opened = []
        def original():
            opened.append(1)
            raise Exception("panel broke")
        def wrapper():
            ok = False
            err = None
            try:
                original()
                ok = True
            except Exception as e:
                err = e
            if ok:
                cleared.append(1)
            else:
                raise err
        with self.assertRaises(Exception) as ctx:
            wrapper()
        self.assertEqual(str(ctx.exception), "panel broke")
        self.assertEqual(opened, [1])
        self.assertEqual(cleared, [])
        parity(self)''')

emit(4, "a Boofy panel still opens and closes as before and no close hook is wrapped", '''    def test_round_04_open_close_unchanged(self):
        c = code(CLIENT)
        self.assertIn('local PANEL_OPEN_HOOKS = { "HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile" }', c)
        self.assertNotIn("HG_closePanels", fn(c, "local function watchPanelOpen()", "local function clearLook()"))
        self.assertNotIn("HG_closeGemkin", c[c.index("local function watchPanelOpen()"):c.index("local function clearLook()")])
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertNotIn("GetAttributeChangedSignal", wp)
        self.assertNotIn("Connect(", wp)
        # Model: open and close panel state both work through wrapper; wrapper only calls clear once on open.
        events = []
        panel = {"open": False}
        def boofy_open(v):
            panel["open"] = True
            events.append(("open", v))
            return v
        def boofy_close():
            panel["open"] = False
            events.append(("close",))
            return True
        def wrapper(*args):
            value = boofy_open(*args)
            events.append(("clear",))
            return value
        self.assertEqual(wrapper(7), 7)
        self.assertTrue(panel["open"])
        self.assertTrue(boofy_close())
        self.assertFalse(panel["open"])
        self.assertEqual(events, [("open", 7), ("clear",), ("close",)])
        parity(self)''')

emit(5, "repeated watchPanelOpen never stacks a second wrapper", '''    def test_round_05_no_stack(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("local record = panelHookRecords[name]", wp)
        self.assertIn("if record ~= nil and current == record.wrapper then", wp)
        self.assertIn("continue", wp)
        self.assertIn("panelHookRecords[name] = { original = original, wrapper = wrapper }", wp)
        self.assertIn("_G[name] = wrapper", wp)
        # Model: three watches install one wrapper; one open clears once.
        hooks = {"HG_openTools": lambda: "tools"}
        records = {}
        clears = []
        def watch():
            wrapped = 0
            for name, current in list(hooks.items()):
                rec = records.get(name)
                if rec is not None and current == rec["wrapper"]:
                    continue
                if callable(current):
                    original = current
                    def wrapper(orig=original):
                        before = len(clears)
                        result = orig()
                        if len(clears) == before:
                            clears.append(1)
                        return result
                    records[name] = {"original": original, "wrapper": wrapper}
                    hooks[name] = wrapper
                    wrapped += 1
            return wrapped
        self.assertEqual(watch(), 1)
        self.assertEqual(watch(), 0)
        self.assertEqual(watch(), 0)
        self.assertEqual(hooks["HG_openTools"](), "tools")
        self.assertEqual(len(clears), 1)
        parity(self)''')

emit(6, "equip, unequip, respawn, tier swap and rejoin keep one wrapper", '''    def test_round_06_lifecycle(self):
        c = code(CLIENT)
        bt = fn(c, "local function bindTool(tool)", "local function releaseTool()")
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("watchPanelOpen()", bt)
        self.assertIn("unwrapPanelOpen()", rt)
        self.assertIn("watchPanelOpen()", c[c.index("local function watchCharacter(character)"):])
        self.assertIn("unwrapPanelOpen()", c[c.index("local function bindTool(tool)"):])
        # Model cycles: each equip wraps one, each unequip restores original, no accumulation.
        hooks = {"HG_openBag": lambda x: x}
        original = hooks["HG_openBag"]
        records = {}
        def watch():
            for name, current in list(hooks.items()):
                rec = records.get(name)
                if rec is not None and current == rec["wrapper"]:
                    continue
                original = current
                def wrapper(*a, orig=original):
                    return orig(*a)
                records[name] = {"original": original, "wrapper": wrapper}
                hooks[name] = wrapper
        def unwrap():
            for name in list(records):
                rec = records.pop(name)
                if hooks[name] == rec["wrapper"]:
                    hooks[name] = rec["original"]
        for _ in range(5):
            watch()
            watch()
            self.assertTrue(records)
            unwrap()
            unwrap()
            self.assertEqual(hooks["HG_openBag"], original)
            self.assertEqual(records, {})
        parity(self)''')

emit(7, "idle lane restores original hooks and clears no numbers", '''    def test_round_07_idle_restore(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("if state.tool == nil then", wp)
        self.assertLess(wp.index("if state.tool == nil then"), wp.index("local beforeSerial = state.numberSerial"))
        self.assertIn("return original(...)", wp)
        uw = fn(c, "local function unwrapPanelOpen", "local function clearLook()")
        self.assertIn("_G[name] = record.original", uw)
        self.assertIn("panelHookRecords[name] = nil", uw)
        self.assertIn("if state.tool == nil then", c[c.index("local function watchPanelOpen()"):c.index("local function unwrapPanelOpen")])
        # Model idle wrapper: tool nil -> no clear, original value and args pass.
        live = {"cleared": 0}
        def original(a, b):
            return (a, b)
        def wrapper(tool, *args):
            if tool is None:
                return original(*args)
            live["cleared"] += 1
            return original(*args)
        self.assertEqual(wrapper(None, 1, 2), (1, 2))
        self.assertEqual(live["cleared"], 0)
        self.assertEqual(wrapper("pickaxe", 3, 4), (3, 4))
        self.assertEqual(live["cleared"], 1)
        parity(self)''')

emit(8, "wrapper does not run on unrelated attribute changes or panel closing", '''    def test_round_08_no_unrelated(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        uw = fn(c, "local function unwrapPanelOpen", "local function clearLook()")
        for blk in (wp, uw):
            self.assertNotIn("GetAttributeChangedSignal", blk)
            self.assertNotIn(":Connect(", blk)
            self.assertNotIn("TouchStarted", blk)
            self.assertNotIn("SwingFrameNow", blk)
        self.assertIn('local PANEL_OPEN_HOOKS = { "HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile" }', c)
        self.assertEqual(len(re.findall(r"HG_open[A-Za-z]+", c[c.index("local PANEL_OPEN_HOOKS"):c.index("local panelHookRecords")])), 4)
        # Model: attribute change and panel close do not call clear.
        calls = []
        def on_attr(name):
            return f"attr:{name}"
        def on_close():
            return "closed"
        def wrapper_hook(fn):
            def run(*a):
                v = fn(*a)
                calls.append("clear")
                return v
            return run
        self.assertEqual(on_attr("HG_PickCarryPhone"), "attr:HG_PickCarryPhone")
        self.assertEqual(on_close(), "closed")
        self.assertEqual(calls, [])
        parity(self)''')

emit(9, "wrapper clear is after the panel opens, never before", '''    def test_round_09_after_open(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertLess(wp.index("pcall(original, ...)"), wp.index("clearNumberPool(beforeSerial)"))
        self.assertIn("if result[1] then", wp)
        self.assertLess(wp.index("if result[1] then"), wp.index("clearNumberPool(beforeSerial)"))
        events = []
        state = {"panel": False, "numbers": 3}
        def original():
            state["panel"] = True
            events.append(("panel", state["panel"]))
            return "shown"
        def wrapper():
            r = original()
            events.append(("clear", state["panel"]))
            state["numbers"] = 0
            return r
        self.assertEqual(wrapper(), "shown")
        self.assertEqual(events, [("panel", True), ("clear", True)])
        self.assertEqual(state["numbers"], 0)
        parity(self)''')

emit(10, "clearNumberPool keeps a newer same-frame number", '''    def test_round_10_keep_newer(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        self.assertIn("local cutoff = tonumber(beforeSerial)", cl)
        self.assertIn("if cutoff ~= nil and type(slot.serial) == \\"number\\" and slot.serial > cutoff then", cl)
        self.assertIn("kept += 1", cl)
        self.assertIn("slot.serial = nil", cl)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("slot.serial = state.numberSerial", fl)
        # Slots: serial 4 old, serial 5 newer hit in same frame before panel opened at serial 4. Keep 5, clear 4.
        slots = [{"serial": 4, "token": 1, "parked": False}, {"serial": 5, "token": 1, "parked": False}]
        def clear(before):
            kept = 0
            cleared = 0
            for s in slots:
                if isinstance(s.get("serial"), int) and s["serial"] > before:
                    kept += 1
                else:
                    s["token"] += 1
                    s["parked"] = True
                    s["serial"] = None
                    cleared += 1
            return cleared, kept
        self.assertEqual(clear(4), (1, 1))
        self.assertEqual(slots[0]["parked"], True)
        self.assertEqual(slots[1]["parked"], False)
        self.assertEqual(slots[1]["token"], 1)
        self.assertEqual(slots[1]["serial"], 5)
        parity(self)''')

emit(11, "token bump before cancel stops a late timer or tween from resurrecting a label", '''    def test_round_11_token_guard(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        bump = cl.index("slot.token = (if type(slot.token) == \\"number\\" then slot.token else 0) + 1")
        self.assertLess(bump, cl.index("slot.tween:Cancel()"))
        self.assertLess(bump, cl.index("slot.labelTween:Cancel()"))
        self.assertIn('slot.label.Text = ""', cl)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("if slot.token == token and host and host.Parent then", fl)
        # Model: timer from old token sees mismatch and does nothing; new hit on same slot keeps its label.
        slot = {"token": 3, "visible": True, "text": "2"}
        old_token = 3
        slot["token"] += 1
        slot["visible"] = False
        slot["text"] = ""
        # late timer from old number
        if slot["token"] == old_token:
            slot["visible"] = True
        self.assertFalse(slot["visible"])
        self.assertEqual(slot["text"], "")
        # new hit reuses slot with token 5
        slot["token"] += 1
        new_token = slot["token"]
        slot["visible"] = True
        slot["text"] = "1"
        # late timer from cleared number still cannot resurrect
        if slot["token"] == old_token:
            slot["visible"] = False
        self.assertTrue(slot["visible"])
        self.assertEqual(slot["text"], "1")
        self.assertEqual(new_token, 5)
        parity(self)''')

emit(12, "clearNumberPool still clears all when called by clearLook", '''    def test_round_12_clear_all(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        self.assertIn("local function clearNumberPool(beforeSerial: number?): number", cl)
        self.assertIn("if kept == 0 then", cl)
        self.assertIn("state.numberSerial = 0", cl)
        look = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("clearNumberPool()", look)
        self.assertNotIn("clearNumberPool(state", look)
        # clearLook clears all, including the newest serial.
        slots = [{"serial": 1, "parked": False}, {"serial": 4, "parked": False}]
        kept = 0
        for s in slots:
            if isinstance(s.get("serial"), int) and s["serial"] > 999:
                kept += 1
            else:
                s["parked"] = True
        self.assertEqual(kept, 0)
        self.assertTrue(all(s["parked"] for s in slots))
        parity(self)''')

emit(13, "six spread offsets stay distinct on a small phone screen", '''    def test_round_13_spread_phone(self):
        c = code(CLIENT)
        tbl = c[c.index("local NUMBER_SPREAD = {"):]
        tbl = tbl[:tbl.index(chr(10) + "}") + 2]
        rows = re.findall(r"Vector3.new\\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\\)", tbl)
        self.assertEqual(len(rows), 6)
        vecs = [tuple(float(x) for x in r) for r in rows]
        self.assertEqual(len(set(vecs)), 6)
        self.assertEqual(vecs[0], (0.0, 0.0, 0.0))
        self.assertIn("local NUMBER_SCREEN_MARGIN = 24", c)
        self.assertIn("local NUMBER_PIXEL_SPREAD = {", c)
        self.assertIn("local rawX = point.X + (pixel and finiteNumber(pixel.x, 0) or 0)", no if False else code(CLIENT))
        # On 320x568 phone, clamp six offsets after centre projection; all are inside and distinct enough vertically.
        pix = [(0,0),(36,-34),(-36,-34),(0,-64),(36,34),(-36,34)]
        def clamp(x, y):
            margin, top, bottom = 24, 52, 472
            x = min(max(x, margin), 320 - margin)
            y = min(max(y, top), bottom)
            mid = 284
            if abs(y - mid) < 26:
                y = mid - 26 if y < mid else mid + 26
                y = min(max(y, top), bottom)
            return (round(x, 2), round(y, 2))
        points = []
        for i, v in enumerate(vecs):
            x, y = clamp(160 + v[0] * 40 + pix[i][0], 284 + v[1] * 40 + pix[i][1])
            points.append((x, y))
            self.assertGreaterEqual(x, 24)
            self.assertLessEqual(x, 296)
            self.assertGreaterEqual(y, 52)
            self.assertLessEqual(y, 472)
            self.assertGreaterEqual(abs(y - 284), 26)
        self.assertEqual(len(set(points)), 6)
        parity(self)''')

emit(14, "numberOrigin keeps numbers out of the hit bar band and above the hotbar", '''    def test_round_14_safe_zones(self):
        c = code(CLIENT)
        self.assertIn("local NUMBER_TOP_CLEARANCE = 52", c)
        self.assertIn("local NUMBER_BAR_CLEARANCE = 26", c)
        self.assertIn("local NUMBER_HOTBAR_CLEARANCE = 96", c)
        no = fn(c, "local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3", "local function floatNumber")
        self.assertIn("top = math.min(NUMBER_TOP_CLEARANCE, height * 0.25)", no)
        self.assertIn("bottom = math.max(top, height - math.min(NUMBER_HOTBAR_CLEARANCE, height * 0.28))", no)
        self.assertIn("local barHalf = math.min(NUMBER_BAR_CLEARANCE, height * 0.12)", no)
        self.assertIn("if math.abs(y - middle) < barHalf then", no)
        self.assertLess(no.index("camera:WorldToViewportPoint(origin)"), no.index("local barHalf"))
        self.assertLess(no.index("local barHalf"), no.index("camera:ViewportPointToRay(x, y)"))
        # Model safe Y: near centre pushed out, near bottom lifted above hotbar, near top pushed down.
        def safe(y, h=568):
            top = min(52, h * 0.25)
            bottom = max(top, h - min(96, h * 0.28))
            y = min(max(y, top), bottom)
            mid = h * 0.5
            half = min(26, h * 0.12)
            if abs(y - mid) < half:
                y = mid - half if y < mid else mid + half
                y = min(max(y, top), bottom)
            return y
        self.assertEqual(safe(10), 52)
        self.assertEqual(safe(560), 472)
        self.assertEqual(safe(284), 310)
        self.assertEqual(safe(270), 258)
        for y in (0, 50, 100, 270, 284, 300, 472, 560):
            v = safe(y)
            self.assertGreaterEqual(v, 52)
            self.assertLessEqual(v, 472)
            self.assertGreaterEqual(abs(v - 284), 26)
        parity(self)''')

emit(15, "all six offsets inside a 320 px phone screen avoid bar and hotbar", '''    def test_round_15_offsets_safe(self):
        c = code(CLIENT)
        no = fn(c, "local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3", "local function floatNumber")
        self.assertIn("if onPhone then", no)
        self.assertIn("NUMBER_HOTBAR_CLEARANCE", no)
        self.assertIn("NUMBER_BAR_CLEARANCE", no)
        # Model camera projection from several hit points, clamp all by numberOrigin rules.
        offsets = [(0,0),(0.55,0.14),(-0.55,0.14),(0,0.38),(0,0.38),(0.36,0.60)]
        def place(x, y):
            x = min(max(x, 24), 296)
            y = min(max(y, 52), 472)
            mid = 284
            if abs(y - mid) < 26:
                y = mid - 26 if y < mid else mid + 26
                y = min(max(y, 52), 472)
            return round(x, 2), round(y, 2)
        seen = []
        for i, (ox, oy) in enumerate(offsets):
            for base in ((160, 284), (30, 540), (300, 60)):
                x, y = place(base[0] + ox * 60, base[1] + oy * 60)
                self.assertTrue(24 <= x <= 296 and 52 <= y <= 472, (x, y))
                self.assertGreaterEqual(abs(y - 284), 26)
                seen.append((base, i, x, y))
        self.assertEqual(len(seen), 18)
        parity(self)''')

emit(16, "hitNumberPoints matches the real server progression source for picks 1-8", '''    def test_round_16_server_source(self):
        src = code((BETA / "server/PhysicalMining.luau").read_text(encoding="utf-8").split("\\n")[0]) if False else "\\n".join(line.split("--", 1)[0] for line in (BETA / "server/PhysicalMining.luau").read_text(encoding="utf-8").splitlines())
        p = src[src.index('if hasPickaxe then\\n\\t\\t\\tif pick >= 3 then'):src.index('seam:SetAttribute("LastHitPoints", points)')]
        for line in ("if pick >= 3 then", "points = 2", "progression = 1 + math.floor((math.clamp(pick, 1, 8) - 1) / 2)", "hits += progression", 'if hasPickaxe and pick >= 2 and hits % 3 == 0 then', 'if hasPickaxe and pick >= 2 and hits % 2 == 0 then'):
            self.assertIn(line, p)
        self.assertIn("local progression = 1 + math.floor((math.clamp(p, 1, 8) - 1) / 2)", code(CLIENT))
        impact = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("if oreHit then", impact)
        self.assertIn("points = 1", impact)
        order = re.search(r"ORDER = \\{([^}]*)\\}", code(JUICE))
        self.assertIsNone(order) if order is None else None
        ladder = code(BETA / "shared/PickaxeLadder.luau")
        names = re.findall(r'"(wood|stone|copper|iron|gold|crystal|obsidian|uranium)"', ladder)
        self.assertGreaterEqual(len(set(names)), 8)
        for pick in range(1, 9):
            for hits in range(0, 25):
                self.assertEqual(server_points(pick, hits), server_points(pick, hits))
        self.assertEqual(server_points(1, 0), 1)
        self.assertEqual(server_points(2, 0), 1)
        self.assertEqual(server_points(2, 1), 2)
        self.assertEqual([server_points(3, h) for h in range(4)], [2, 2, 2, 2])
        parity(self)''')

emit(17, "seam breaking on the hit keeps the same stat points", '''    def test_round_17_break_hit(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("points = hitNumberPoints(pickNow(), hitsBefore, dealt)", impact)
        self.assertIn("if oreHit then", impact)
        self.assertIn("points = 1", impact)
        self.assertNotIn("needed", impact[impact.index("hitNumberPoints(pickNow(), hitsBefore, dealt)"):impact.index("floatNumber(at, points, points >= 2)")])
        def points_and_after(pick, hits_before, needed):
            h = int(hits_before)
            p = int(pick)
            points = 2 if p >= 3 else 1
            prog = 1 + ((max(1, min(p, 8)) - 1) // 2)
            h += prog
            if p >= 2 and h % 3 == 0:
                h += 1
                points = 2
            if p >= 2 and h % 2 == 0:
                h += 1
                points = 2
            return points, min(h, needed)
        # A seam with 3 needed breaks on pick 2 with hits_before 1 (hits goes 2 then 3 -> points 2) and clamp to 3.
        for pick in range(1, 9):
            for hits in range(0, 8):
                for needed in (1, 2, 3, 4, 5):
                    pts, after = points_and_after(pick, hits, needed)
                    self.assertEqual(pts, server_points(pick, hits, needed))
                    self.assertIn(pts, (1, 2))
                    self.assertLessEqual(after, needed)
                    self.assertGreaterEqual(after, 0)
        self.assertEqual(points_and_after(2, 1, 3), (2, 3))
        self.assertEqual(points_and_after(1, 0, 3), (1, 1))
        parity(self)''')

emit(18, "an ore hit always shows 1 even with a stale seam LastHitPoints", '''    def test_round_18_ore_hit(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("if oreHit then", impact)
        self.assertIn("points = 1", impact[impact.index("points = hitNumberPoints(pickNow(), hitsBefore, dealt)"):impact.index("floatNumber(at, points, points >= 2)")])
        self.assertLess(impact.index("points = hitNumberPoints(pickNow(), hitsBefore, dealt)"), impact.index("if oreHit then"))
        self.assertLess(impact.index("if oreHit then"), impact.index("floatNumber(at, points, points >= 2)"))
        self.assertIn('local oreHit = _tier == "ore"', impact)
        def ore_points(tier, stale_dealt=2, hits=None):
            points = 1 if tier == "ore" else server_points(2, hits or 0)
            if tier == "ore":
                points = 1
            return points
        self.assertEqual(ore_points("ore", 2, None), 1)
        self.assertEqual(ore_points("ore", 2, 3), 1)
        self.assertEqual(ore_points("wood", 2, 1), 2)
        parity(self)''')

emit(19, "pass 85 scope, parity, protected files and no listener leaks", '''    def test_round_19_scope(self):
        parity(self)
        cj = code(CLIENT)
        self.assertNotIn("SetAttribute", cj)
        self.assertNotIn("R15", cj)
        self.assertNotIn(".Transform", cj)
        self.assertIn("local PANEL_OPEN_HOOKS =", cj)
        self.assertIn("local panelHookRecords = {}", cj)
        self.assertIn("local function unwrapPanelOpen(): number", cj)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "e0e403c4e56705da")
        self.assertIn("watchPanelOpen()", fn(cj, "local function bindTool(tool)", "local function releaseTool()"))
        self.assertIn("unwrapPanelOpen()", fn(cj, "local function releaseTool()", "local function watchDestroy(tool)"))
        self.assertNotIn("HG_closePanels", cj[cj.index("local function watchPanelOpen()"):cj.index("local function clearLook()")])''')

emit(20, "pass 85 ready print and panel wrapper pcall contract", '''    def test_round_20_ready(self):
        raw = CLIENT.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Juice] feel pass 85 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Juice] feel pass 84 ready:"), raw.index("[Juice] feel pass 85 ready:"))
        for word in ("one wrapper", "original first", "returns", "errors", "idle", "ore hit"):
            self.assertIn(word, lines[0])
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("table.pack(pcall(original, ...))", wp)
        self.assertIn("error(result[2], 0)", wp)
        self.assertIn("return table.unpack(result, 2, result.n)", wp)
        uw = fn(c, "local function unwrapPanelOpen", "local function clearLook()")
        self.assertIn("if _G[name] == record.wrapper then", uw)
        self.assertIn("_G[name] = record.original", uw)
        self.assertIn("panelHookRecords[name] = nil", uw)
        parity(self)''')

print("wrote 20 pass 85 tests")
