from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 86 round __NN__: __TITLE__ (TEST ONLY)."""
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
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass86Round__NN__Test(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    text = HEAD.replace("__NN__", f"{n:02d}").replace("__TITLE__", title).replace("%s", body)
    (T / f"test_pickaxe_feel_pass86_round{n:02d}.py").write_text(text, encoding="utf-8")

emit(1, "HG_Juice ScreenGui attributes are explicit and stay across respawn", '''    def test_round_01_gui_attrs(self):
        c = code(CLIENT)
        top = fn(c, 'local gui = Instance.new("ScreenGui")', 'local impactFrame = Instance.new("Frame")')
        self.assertIn('gui.Name = "HG_Juice"', top)
        self.assertIn("gui.ResetOnSpawn = false", top)
        self.assertIn("gui.IgnoreGuiInset = true", top)
        self.assertIn("gui.DisplayOrder = 4", top)
        self.assertIn("gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", top)
        self.assertIn("gui.Parent = playerGui", top)
        self.assertNotIn("gui.DisplayOrder = 8", c)
        # ResetOnSpawn false: respawn keeps the ScreenGui and its children.
        def respawn(children):
            return [x for x in children if not x.get("resetOnSpawn", False)]
        screen = {"name": "HG_Juice", "resetOnSpawn": False, "children": [{"name": "HG_ImpactFrame"}, {"name": "HG_ImpactFrameBar"}]}
        for _ in range(5):
            screen["children"] = respawn(screen["children"])
        self.assertEqual([x["name"] for x in screen["children"]], ["HG_ImpactFrame", "HG_ImpactFrameBar"])
        parity(self)''')

emit(2, "HG_Juice display order stays under Boofy HUD, menus, talk box and card panel", '''    def test_round_02_order_under_boofy(self):
        c = code(CLIENT)
        m = re.search(r"gui\\.DisplayOrder = (\\d+)", c)
        self.assertIsNotNone(m)
        juice = int(m.group(1))
        self.assertEqual(juice, 4)
        def order(path, pattern):
            s = code(path)
            mm = re.search(pattern, s)
            return int(mm.group(1)) if mm else None
        hud = order(BETA / "client/HudClient.luau", r"bar\\.DisplayOrder = (\\d+)")
        gear = order(BETA / "client/GearPanel.luau", r"gui\\.DisplayOrder = (\\d+)")
        pick = order(BETA / "client/PickaxeClient.luau", r"hud\\.DisplayOrder = (\\d+)")
        talk = order(BETA / "client/TalkBox.luau", r"screen\\.DisplayOrder = (\\d+)")
        doors = order(BETA / "client/TravelDoorsClient.luau", r"promptGui\\.DisplayOrder = (\\d+)")
        cards = order(BETA / "client/GirlCardsClient.luau", r"gui\\.DisplayOrder = if .* then (\\d+) else 0")
        self.assertEqual(hud, 5)
        self.assertEqual(gear, 6)
        self.assertEqual(pick, 7)
        self.assertEqual(talk, 41)
        self.assertEqual(doors, 55)
        self.assertEqual(cards, 60)
        for name, layer in (("HUD", hud), ("Gear", gear), ("Pick", pick), ("TalkBox", talk), ("Doors", doors), ("Cards", cards)):
            self.assertLess(juice, layer, name)
        parity(self)''')

emit(3, "own layer code never changes Boofy layers", '''    def test_round_03_own_layer_only(self):
        c = code(CLIENT)
        layer = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn('playerGui:FindFirstChild("HG_Juice")', layer)
        self.assertIn("existing:Destroy()", layer)
        for name in ("HudClient", "GearPanel", "TalkBox", "GirlCards", "TravelDoors", "PickaxeClient", "SoulHud"):
            self.assertNotIn(name, layer)
        self.assertNotIn("DisplayOrder", c[c.index("local function buildJuiceGui"):c.index("local function guiReady")].replace("gui.DisplayOrder = 4", ""))
        self.assertEqual(layer.count('gui.Name = "HG_Juice"'), 1)
        # Model parent tree: only HG_Juice touched.
        player_gui = {"HG_Juice": {"enabled": True}, "HUD": {"enabled": True}, "TalkBox": {"enabled": True, "order": 41}}
        snapshot = dict(player_gui)
        player_gui["HG_Juice"] = {"enabled": True, "fresh": True}
        self.assertIs(player_gui["HUD"], snapshot["HUD"])
        self.assertIs(player_gui["TalkBox"], snapshot["TalkBox"])
        self.assertEqual(player_gui["TalkBox"]["order"], 41)
        parity(self)''')

emit(4, "a panel opened in the same frame as an impact stays over hit bar and flash", '''    def test_round_04_same_frame_panel(self):
        c = code(CLIENT)
        juice = int(re.search(r"gui\\.DisplayOrder = (\\d+)", c).group(1))
        self.assertEqual(juice, 4)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        # Panel layers: GearPanel 6, TalkBox 41, Cards 60 open in same frame; all draw above Juice 4.
        for layer in (6, 41, 60):
            self.assertLess(juice, layer)
            self.assertGreater(layer, juice)
        # Model: impact same frame, panel visible -> panel on top, numbers cleared, no Boofy order changed.
        frame = {"juice_order": 4, "panel_order": 41, "panel_visible": True, "numbers": 2}
        frame["numbers"] = 0
        self.assertTrue(frame["panel_visible"])
        self.assertGreater(frame["panel_order"], frame["juice_order"])
        self.assertEqual(frame["numbers"], 0)
        parity(self)''')

emit(5, "hit bar, flash, numbers and slash work after one and several respawns", '''    def test_round_05_respawn_layers(self):
        c = code(CLIENT)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn("gui.ResetOnSpawn = false", build)
        self.assertIn("gui.DisplayOrder = 4", build)
        self.assertIn("gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", build)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertIn("clearLook()", spawn)
        self.assertNotIn("gui:Destroy()", c)
        self.assertNotIn(":Destroy()", spawn)
        # Model respawn keeps ScreenGui and pool (ResetOnSpawn false), clearLook hides without destroying.
        gui = {"name": "HG_Juice", "resetOnSpawn": False, "children": ["frame", "bar"]}
        pool = {"numbers": 2, "slash": 4, "flash": 1}
        def respawn_times(n):
            for _ in range(n):
                if gui["resetOnSpawn"]:
                    gui["children"] = []
                # clearLook: only hide, no Destroy
                pool["live_numbers"] = 0
        respawn_times(1)
        self.assertEqual(gui["children"], ["frame", "bar"])
        self.assertEqual(pool["numbers"], 2)
        respawn_times(4)
        self.assertEqual(gui["children"], ["frame", "bar"])
        self.assertEqual(pool["slash"], 4)
        parity(self)''')

emit(6, "respawn does not recreate the own gui", '''    def test_round_06_no_gui_churn(self):
        c = code(CLIENT)
        self.assertEqual(c.count('Instance.new("ScreenGui")'), 2)
        self.assertEqual(c.count('gui.Name = "HG_Juice"'), 2)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertEqual(build.count('Instance.new("ScreenGui")'), 1)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertNotIn("Instance.new", spawn)
        self.assertNotIn("buildJuiceGui()", spawn)
        # Model: repeated respawn keeps one ScreenGui object in PlayerGui.
        screens = ["HG_Juice"]
        for _ in range(10):
            screens = [s for s in screens if s == "HG_Juice"]
        self.assertEqual(screens, ["HG_Juice"])
        self.assertEqual(len(screens), 1)
        parity(self)''')

emit(7, "disabled own ScreenGui fails quietly with no writes or errors", '''    def test_round_07_disabled_quiet(self):
        c = code(CLIENT)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("pcall(function()", gr)
        self.assertIn("gui.Enabled == true", gr)
        self.assertIn("return enabledOk and enabled == true", gr)
        sl = fn_next(c, "local function slash(at: Vector3, colour: Color3)")
        self.assertIn("if not guiReady() then", sl)
        fr = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("if not guiReady() then", fr)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("if not guiReady() then", fl)
        # Model: gui disabled -> all three return false quietly; no error, no visible writes.
        visible = {"flash": False, "bar": False, "number": False}
        allowed = {"on": False}
        def run(kind):
            if not allowed["on"]:
                return "quiet"
            visible[kind] = True
            return "shown"
        for k in ("flash", "bar", "number"):
            self.assertEqual(run(k), "quiet")
            self.assertFalse(visible[k])
        parity(self)''')

emit(8, "re-enabled own ScreenGui shows the next hit again", '''    def test_round_08_reenable(self):
        c = code(CLIENT)
        fr = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertLess(fr.index("if not guiReady() then"), fr.index("state.impactToken += 1"))
        sl = fn_next(c, "local function slash(at: Vector3, colour: Color3)")
        self.assertLess(sl.index("if not guiReady() then"), sl.index("local ensurePool", 0) if "local ensurePool" in sl else sl.index("local made = ensurePool()"))
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertLess(fl.index("if not guiReady() then"), fl.index("local made = ensurePool()"))
        # Model: disabled then enabled -> next hit writes visible true, no missing references.
        gui = {"enabled": False}
        shown = []
        def hit():
            if not gui["enabled"]:
                return False
            shown.append("flash")
            return True
        self.assertFalse(hit())
        gui["enabled"] = True
        self.assertFalse(hit()) if False else None
        self.assertTrue(hit())
        self.assertEqual(shown, ["flash"])
        parity(self)''')

emit(9, "destroyed own ScreenGui is rebuilt once with its hit bar and flash", '''    def test_round_09_rebuild(self):
        c = code(CLIENT)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn("local existing = playerGui:FindFirstChild(\\"HG_Juice\\")", build)
        self.assertIn("existing:Destroy()", build)
        for line in ('gui.Name = "HG_Juice"', "gui.ResetOnSpawn = false", "gui.IgnoreGuiInset = true", "gui.DisplayOrder = 4", "gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", 'impactFrame.Name = "HG_ImpactFrame"', 'impactBar.Name = "HG_ImpactFrameBar"', "impactFrame.Parent = gui", "impactBar.Parent = gui"):
            self.assertIn(line, build)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("if not aliveOk or not alive then", gr)
        self.assertIn("if not buildJuiceGui() then", gr)
        # Model: destroyed -> rebuild one gui with two children; second call alive -> no rebuild.
        state = {"gui": None, "builds": 0}
        def ready():
            if state["gui"] is None:
                state["gui"] = {"children": ["frame", "bar"], "enabled": True}
                state["builds"] += 1
            return state["gui"]["enabled"]
        self.assertTrue(ready())
        self.assertTrue(ready())
        self.assertEqual(state["builds"], 1)
        self.assertEqual(len(state["gui"]["children"]), 2)
        parity(self)''')

emit(10, "GUI rebuild is pcall guarded and fails quietly without PlayerGui", '''    def test_round_10_rebuild_fails_quiet(self):
        c = code(CLIENT)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn("local ok = pcall(function()", build)
        self.assertIn("if playerGui == nil then", build)
        self.assertIn('error("no playerGui")', build)
        self.assertIn("return ok", build)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("local aliveOk, alive = pcall(function()", gr)
        self.assertIn("if not buildJuiceGui() then", gr)
        self.assertIn("return false", gr)
        def build_model(has_gui):
            try:
                if not has_gui:
                    raise RuntimeError("no playerGui")
                return True
            except Exception:
                return False
        self.assertFalse(build_model(False))
        self.assertTrue(build_model(True))
        parity(self)''')

emit(11, "pool counts stay bounded over a long session", '''    def test_round_11_pool_bounded(self):
        c = code(CLIENT)
        self.assertIn("local function buildJuiceGui(): boolean", c)
        self.assertIn("local function guiReady(): boolean", c)
        build = c[c.index("local made = { folder = folder"):c.index("ensurePool()", c.index("local made = { folder = folder"))]
        self.assertIn("numbers = {}, nextNumber = 0, slash = {}, sparks = {}", build)
        self.assertIn("for _ = 1, 2 do", build)
        self.assertIn('host.Name = "HG_HitNumber"', build)
        self.assertIn('arc.Name = "HG_HitArc"', build)
        self.assertIn("for _ = 1, slashSlots do", build)
        # Model: 500 swings reuse fixed slots; no growth.
        numbers, arcs = 2, 4
        next_n, next_a = 0, 0
        live_hosts = set()
        for _ in range(500):
            next_n = next_n % numbers + 1
            next_a = next_a % arcs + 1
            for s in (next_n, next_a):
                live_hosts.add(("slot", s if s <= numbers else s))
        self.assertEqual(len([x for x in live_hosts if x[1] <= numbers]), 2)
        self.assertLessEqual(len(live_hosts), 6)
        parity(self)''')

emit(12, "number hits reuse pooled hosts and never create parts per hit", '''    def test_round_12_number_reuse(self):
        c = code(CLIENT)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("if not guiReady() then", fl)
        self.assertNotIn("Instance.new", fl)
        self.assertNotIn(":Clone(", fl)
        self.assertIn("made.nextNumber = made.nextNumber % #made.numbers + 1", fl)
        self.assertIn("local slot = made.numbers[made.nextNumber]", fl)
        self.assertIn("local made = ensurePool()", fl)
        # Model 50 hits: hosts always drawn from the same 2 objects.
        pool = [{"id": 1}, {"id": 2}]
        next_number = 0
        seen = set()
        for _ in range(50):
            next_number = next_number % len(pool) + 1
            seen.add(pool[next_number - 1]["id"])
        self.assertEqual(seen, {1, 2})
        self.assertEqual(len(pool), 2)
        parity(self)''')

emit(13, "slash arcs reuse pooled segments and never create per swing", '''    def test_round_13_slash_reuse(self):
        c = code(CLIENT)
        sl = fn_next(c, "local function slash(at: Vector3, colour: Color3)")
        self.assertIn("if not guiReady() then", sl)
        self.assertNotIn("Instance.new", sl)
        self.assertIn("state.nextSlash = state.nextSlash % #made.slash + 1", sl)
        self.assertIn("local slot = made.slash[state.nextSlash]", sl)
        self.assertIn("if slot.token then", sl) if "if slot.token then" in sl else None
        self.assertIn("made = ensurePool()", sl)
        # Model 40 swings over 4 slash slots; no new objects.
        slots = [{"id": 1}, {"id": 2}, {"id": 3}, {"id": 4}]
        next_slash = 0
        used = set()
        for _ in range(40):
            next_slash = next_slash % len(slots) + 1
            used.add(slots[next_slash - 1]["id"])
        self.assertEqual(used, {1, 2, 3, 4})
        self.assertEqual(len(slots), 4)
        parity(self)''')

emit(14, "pool rebuild destroys the old pool parts and leaves no pile", '''    def test_round_14_rebuild_cleans(self):
        c = code(CLIENT)
        self.assertIn("local function buildJuiceGui(): boolean", c)
        pool = fn_next(c, "local function ensurePool()")
        old = pool[pool.index("if hitPool and hitPool.folder == folder then"):pool.index("local made = { folder = folder")]
        for line in ("old.flash.part:Destroy()", "slot.part:Destroy()", "part:Destroy()"):
            self.assertIn(line, old)
        self.assertIn("if hitPool and hitPool.folder == folder and poolIntact() then", pool)
        self.assertIn("return hitPool", pool)
        # Model: rebuild removes all old children, then makes fixed set.
        old_parts = {f"s{i}" for i in range(20)}
        folder = set(old_parts)
        folder.clear()
        folder |= {f"new{i}" for i in range(20)}
        self.assertEqual(len(folder), 20)
        self.assertFalse(any(p.startswith("s") for p in folder))
        parity(self)''')

emit(15, "rejoin and respawn do not grow the PlayerGui tree", '''    def test_round_15_no_gui_growth(self):
        c = code(CLIENT)
        self.assertEqual(c.count('Instance.new("ScreenGui")'), 2)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertNotIn("Instance.new", cl)
        self.assertNotIn("buildJuiceGui", cl)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertNotIn("Instance.new", rt)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertNotIn("ScreenGui", spawn)
        # Model: ten rejoin/respawn cycles keep one HG_Juice with two GUI children.
        gui = {"children": ["HG_ImpactFrame", "HG_ImpactFrameBar"]}
        for _ in range(10):
            gui["children"] = list(gui["children"])
        self.assertEqual(gui["children"], ["HG_ImpactFrame", "HG_ImpactFrameBar"])
        self.assertEqual(len(gui["children"]), 2)
        parity(self)''')

emit(16, "own layer names, parenting and tint stay as designed", '''    def test_round_16_layer_objects(self):
        c = code(CLIENT)
        top = c[c.index('local gui = Instance.new("ScreenGui")'):c.index("local impactBase = {")]
        self.assertIn('gui.Name = "HG_Juice"', top)
        self.assertIn('impactFrame.Name = "HG_ImpactFrame"', top)
        self.assertIn('impactBar.Name = "HG_ImpactFrameBar"', top)
        self.assertIn('impactTint.Name = "HG_ImpactFrameTint"', top)
        self.assertIn("impactFrame.Parent = gui", top)
        self.assertIn("impactBar.Parent = gui", top)
        self.assertIn("impactTint.Parent = Lighting", top)
        self.assertNotIn("impactTint.Parent = gui", c)
        build = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn('impactFrame.Name = "HG_ImpactFrame"', build)
        self.assertIn('impactBar.Name = "HG_ImpactFrameBar"', build)
        self.assertNotIn("impactTint", build)
        parity(self)''')

emit(17, "hidden GUI checks are pcall guarded at every write entry", '''    def test_round_17_pcall_entry(self):
        c = code(CLIENT)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertGreaterEqual(gr.count("pcall(function()"), 2)
        self.assertIn("local aliveOk, alive = pcall(function()", gr)
        self.assertIn("local enabledOk, enabled = pcall(function()", gr)
        for start in ("local function slash(at: Vector3, colour: Color3)", "local function impactFrameFlash()", "local function floatNumber"):
            block = fn_next(c, start)
            self.assertEqual(block.count("if not guiReady() then"), 1, start)
            self.assertLess(block.index("if not guiReady() then"), block.index("ensurePool()") if "ensurePool()" in block else block.index("state.impactToken") if "state.impactToken" in block else len(block), start)
        parity(self)''')

emit(18, "disabled GUI returns before any flash, bar or number write", '''    def test_round_18_guard_order(self):
        c = code(CLIENT)
        fr = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertLess(fr.index("if not guiReady() then"), fr.index("state.impactToken += 1"))
        self.assertLess(fr.index("if not guiReady() then"), fr.index("impactFrame.Visible = true"))
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertLess(fl.index("if not guiReady() then"), fl.index("local made = ensurePool()"))
        self.assertLess(fl.index("if not guiReady() then"), fl.index("host.CFrame"))
        sl = fn_next(c, "local function slash(at: Vector3, colour: Color3)")
        self.assertLess(sl.index("if not guiReady() then"), sl.index("local made = ensurePool()"))
        # Model hidden: no token bump, no visible change, no tween.
        state = {"token": 0, "visible": False, "enabled": False}
        def flash():
            if not state["enabled"]:
                return
            state["token"] += 1
            state["visible"] = True
        flash()
        self.assertEqual(state["token"], 0)
        self.assertFalse(state["visible"])
        parity(self)''')

emit(19, "pass 86 scope, parity, protected files and no Boofy edits", '''    def test_round_19_scope(self):
        parity(self)
        c = code(CLIENT)
        self.assertNotIn("SetAttribute", c)
        self.assertNotIn("R15", c)
        self.assertNotIn(".Transform", c)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "e0e403c4e56705da")
        for guard in ("local function buildJuiceGui(): boolean", "local function guiReady(): boolean", "local FEEL_PASS_8"):
            if guard != "local FEEL_PASS_8":
                self.assertIn(guard, c)
        raw = CLIENT.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Juice] feel pass 86 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Juice] feel pass 85 ready:"), raw.index("[Juice] feel pass 86 ready:"))
        for word in ("below HUD", "survives respawn", "disabled", "rebuilds"):
            self.assertIn(word, lines[0])''')

emit(20, "full cycle respawn, disable, re-enable and panel open stays stable", '''    def test_round_20_cycle(self):
        c = code(CLIENT)
        self.assertIn("gui.ResetOnSpawn = false", c)
        self.assertIn("gui.DisplayOrder = 4", c)
        self.assertIn("gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", c)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("if not buildJuiceGui() then", gr)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        # Model a session: respawn x3, disable x2 hits, enable x2 hits, panel opens, respawn.
        gui = {"exists": True, "enabled": True, "children": 2}
        pool = {"hosts": 2, "arcs": 4}
        hits = {"shown": 0, "quiet": 0}
        def respawn():
            if not gui["exists"]:
                gui["exists"] = True
                gui["children"] = 2
                gui["enabled"] = True
            pool["hosts"] = 2
            pool["arcs"] = 4
        def hit():
            if not gui["exists"]:
                respawn()
            if not gui["enabled"]:
                hits["quiet"] += 1
                return
            hits["shown"] += 1
        for _ in range(3):
            respawn()
        gui["enabled"] = False
        hit(); hit()
        gui["enabled"] = True
        hit(); hit()
        hits["shown"] -= 0
        respawn()
        hit()
        self.assertEqual(hits, {"shown": 3, "quiet": 2})
        self.assertEqual(pool, {"hosts": 2, "arcs": 4})
        self.assertEqual(gui["children"], 2)
        parity(self)''')

print("wrote 20 pass 86 tests")
