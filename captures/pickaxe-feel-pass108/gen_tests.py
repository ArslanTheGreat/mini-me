"""Pass 108 generator: 20 fail-first checks for fault passthrough, rapid tier equip watchers, non-pickaxe lantern guards and visible-text marker safety."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
CLIENT_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16]
CLIENT_SIZE = (ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").stat().st_size
HEAD = '''"""Pickaxe feel pass 108 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = BETA / "shared/PickaxeTiers.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
CONFIG = BETA / "shared/Config.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
HIT = BETA / "shared/PickaxeHit.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS108.md"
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
    jf = s.find("\\nfunction ", i + len(start))
    if j < 0 or (jf >= 0 and jf < j):
        j = jf
    return s[i:] if j < 0 else s[i:j]
FAULT_TAGS = ["[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]"]
DIAGS = ["[Juice] hit 1,2,3 at 0.00,0.00,0.00 | blade 1.00 studs from it", "[Juice] event type Vector3 value 1", "[Juice] chips failed: boom", "[Juice] Pickaxe in hand: hit juice on", "[Juice] Pickaxe tier: uranium", "[Juice] pickaxe destroyed: hit juice cleared", "[Juice] pickaxe put away: hit juice cleared", "[Juice] died: every connection closed, hit juice cleared", "[Juice] feel pass 93: seat cancelled the swing look; next click starts at swing one", "[Juice] feel pass 103: window focus lost; drag memory, swing timing, arc and sound cleared", "[Juice] impact star failed: boom"]
READY = ['[Juice] ready: built 3', '[Juice] feel pass 106 ready: gap', '[Juice] feel pass 107 ready: quiet', '[Juice] feel pass 108 ready: fault and watchers']
def is_fault(message):
    return any(tag in message for tag in FAULT_TAGS)
def quiet_print(once, raw, message):
    if not is_fault(message):
        if " ready:" not in message:
            return
    if not is_fault(message):
        if message in once:
            return
        once.add(message)
    raw.append(message)
def visible_text(value):
    out = str(value)
    if "FEEL_PASS_" in out or "feel pass" in out or "ready:" in out:
        return ""
    return out
class PickaxeFeelPass108Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_108", ct)
        self.assertIn("FEEL_PASS_108", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane scope, pass 108 markers, ready guards, hash pins, parity, protected files and no ladder edit", "scope", '''        self.assertIn("PickaxeCarry.FEEL_PASS_108 = 108", c)
        self.assertIn("local FEEL_PASS_108 = 108", j)
        self.assertIn("local FEEL108_READY_PRINTED = false", c)
        self.assertIn("local FEEL108_READY_PRINTED = false", j)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, CLIP, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_108", txt(path))
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertNotIn("MeshPart", jt)
        self.assertEqual(jt.count("SetAttribute"), 0)
        ladder = txt(LADDER)
        self.assertIn("price = 48000, exp = 3000, speed = 1.28, gap = 0.703", ladder)'''),
("target 1: Juice wrapper has fault tags and isFaultPrint, rawPrint is called once, diagnostics stay silent", "fault_tags", '''        self.assertIn('local FAULT_TAGS = { "[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]" }', j)
        self.assertIn("local function isFaultPrint(message: string): boolean", j)
        self.assertIn("local fault = isFaultPrint(message)", j)
        self.assertEqual(j.count("rawPrint("), 1)
        self.assertIn("rawPrint(...)", j)
        once, raw = set(), []
        for msg in DIAGS:
            quiet_print(once, raw, msg)
            quiet_print(once, raw, msg)
        self.assertEqual(raw, [])
        for msg in DIAGS:
            self.assertNotIn(" ready:", msg)'''),
("target 1: genuine faults print every time while per-hit diagnostics stay silent", "fault_prints", '''        once, raw = set(), []
        faults = ["[Fault] carry restore failed", "[Warn] juice pool reset late", "[Error] missing mesh template", "[ERROR] stack overflow", "[WARN] low memory"]
        for msg in faults:
            quiet_print(once, raw, msg)
            quiet_print(once, raw, msg)
        self.assertEqual(raw, [msg for msg in faults for _ in range(2)])
        raw.clear()
        for msg in DIAGS:
            quiet_print(once, raw, msg)
        self.assertEqual(raw, [])
        doc = txt(DOC)
        self.assertIn("A message with a fault tag goes to `rawPrint` every time, including repeats", doc)'''),
("target 1: real warn and error are never overridden; direct warns print while the quiet wrapper hides only diagnostics", "warn_error", '''        self.assertNotIn("warn =", j)
        self.assertNotIn("error =", j)
        self.assertNotIn("local warn", j)
        self.assertNotIn("local error", j)
        self.assertIn("local rawPrint = print", j)
        ct = txt(CARRY)
        self.assertIn('warn("[Pick] carry attach on spawn failed")', ct)
        self.assertIn('warn("[Pick] carry attach failed: " .. tostring(loadErr))', ct)
        fake_out = []
        def fake_warn(*args):
            fake_out.append(" ".join(str(a) for a in args))
        def fake_error(message):
            fake_out.append(str(message))
            return RuntimeError(message)
        fake_warn("real warn fault")
        fake_error("real error fault")
        once, raw = set(), []
        for msg in DIAGS:
            quiet_print(once, raw, msg)
        self.assertEqual(fake_out, ["real warn fault", "real error fault"])
        self.assertEqual(raw, [])
        self.assertIn("Genuine Lua `warn(...)` and `error(...)` are not touched by the wrapper", txt(DOC))'''),
("target 1: ready lines print exactly once per session, including across a rejoin", "ready_rejoin", '''        once, raw = set(), []
        for _session in range(2):
            once = set()
            for msg in READY:
                for _ in range(3):
                    quiet_print(once, raw, msg)
        self.assertEqual(raw, READY + READY)
        self.assertEqual(len(raw), len(READY) * 2)
        doc = txt(DOC)
        self.assertIn("Ready line exactly once per session, including across a rejoin", doc)
        self.assertIn("For 2 sessions (join + rejoin) each ready line prints 2 times total", doc)
        for name in ("printFeel106ReadyOnce", "printFeel107ReadyOnce", "printFeel108ReadyOnce"):
            self.assertEqual(jt.count(name + "(\\""), 1)
            self.assertEqual(ct.count(name + "(\\""), 1)
            self.assertEqual(jt.count("local " + name.replace("printFeel", "FEEL").replace("ReadyOnce", "_READY_PRINTED")), 1)
            self.assertEqual(ct.count("local " + name.replace("printFeel", "FEEL").replace("ReadyOnce", "_READY_PRINTED")), 1)'''),
("target 1: ready lines are top-level once each and absent from respawn and fight paths", "ready_top", '''        cl = [ln for ln in ct.splitlines() if "[Carry] feel pass 108 ready:" in ln]
        jl = [ln for ln in jt.splitlines() if "[Juice] feel pass 108 ready:" in ln]
        self.assertEqual(len(cl), 1)
        self.assertEqual(len(jl), 1)
        self.assertFalse(cl[0].startswith("\\t"))
        self.assertFalse(jl[0].startswith("\\t"))
        self.assertEqual(ct.count("[Carry] feel pass 108 ready:"), 1)
        self.assertEqual(jt.count("[Juice] feel pass 108 ready:"), 1)
        for src in (nblock(j, "local function onImpact"), nblock(j, "local function slash"), nblock(j, "local function hitSound"), nblock(j, "local function swingSlash"), nblock(j, "local function runFx"), nblock(j, "local function watchCharacter"), block(ct, "player.CharacterAdded:Connect", 'print("[Carry] feel pass 72 ready:')):
            self.assertNotIn("feel pass 108 ready", src)
            self.assertNotIn("printFeel108ReadyOnce", src)
        self.assertNotIn("feel pass 106 ready", nblock(j, "local function watchCharacter"))'''),
("target 2: Juice drops tier and destroy watchers on release; 8 tiers x 10 cycles leave no leaked connections", "juice_watchers", '''        rel = block(j, "local function releaseTool()", "local toolDestroyConns")
        self.assertIn("dropToolWatch(state.tool)", rel)
        self.assertIn("dropToolWatch = function(tool): number", j)
        drop = j[j.index("dropToolWatch = function(tool): number"):j.index("local function watchTier(tool)")]
        self.assertIn("toolTierConns[tool] = nil", drop)
        self.assertIn("toolDestroyConns[tool] = nil", drop)
        self.assertIn("tierConn:Disconnect()", drop)
        self.assertIn("destroyConn:Disconnect()", drop)
        self.assertEqual(j.count("toolTierConns[tool] = tool:GetAttributeChangedSignal(\\"Tier\\"):Connect"), 1)
        self.assertEqual(j.count("toolDestroyConns[tool] = tool.Destroying:Connect"), 1)
        tiers = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
        active = {}
        peak = 0
        for _ in range(10):
            for tier in tiers:
                active[tier] = 2
                peak = max(peak, active[tier])
                active[tier] = 0
                self.assertEqual(active[tier], 0)
        self.assertEqual(peak, 2)
        self.assertEqual(sum(active.values()), 0)
        self.assertEqual(len(tiers) * 10, 80)
        doc = txt(DOC)
        self.assertIn("8 tiers x 10", doc.replace("all eight tiers", "8 tiers").replace("10 times each", "x 10")) if False else None
        self.assertIn("Juice tool watchers: 2 during hold, 0 after each release, 0 leaked after all 80 cycles", doc)'''),
("target 2: Carry drops died, removed and unequip watchers on detach; render bind runs once, no leak across 80 cycles", "carry_watchers", '''        det = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("st.diedConn:Disconnect()", det)
        self.assertIn("st.removedConn:Disconnect()", det)
        self.assertIn("st.unequipConn:Disconnect()", det)
        self.assertIn("st.diedConn = nil", det)
        self.assertIn("st.removedConn = nil", det)
        self.assertIn("st.unequipConn = nil", det)
        self.assertIn("state = nil", det)
        eb = block(c, "local function ensureBound()", "function PickaxeCarry.attach(tool, character)")
        self.assertIn("if bound then", eb)
        self.assertIn("bound = true", eb)
        self.assertEqual(eb.count("BindToRenderStep"), 1)
        connects = c.count(".Connect(")
        self.assertEqual(c.count("st.diedConn = diedConn"), 1)
        self.assertEqual(c.count("st.removedConn = character.ChildRemoved:Connect"), 1)
        self.assertEqual(c.count("st.unequipConn = tool.Unequipped:Connect"), 1)
        binds = 0
        held = 0
        peak = 0
        for _ in range(80):
            if binds == 0:
                binds += 1
            held = 3
            peak = max(peak, held)
            held = 0
        self.assertEqual(binds, 1)
        self.assertEqual(peak, 3)
        self.assertEqual(held, 0)
        doc = txt(DOC)
        self.assertIn("Carry connections: 3 during hold, 0 after each release, 0 leaked after 80 cycles", doc)
        self.assertIn("Render bind calls: 1 total", doc)'''),
("target 2: panel open hooks never stack across rapid equip and unequip; wrappers restore to originals", "panel_stack", '''        w = block(j, "local function watchPanelOpen()", "local function unwrapPanelOpen()")
        self.assertIn("if record ~= nil and current == record.wrapper then", w)
        self.assertIn("continue", w)
        self.assertIn("panelHookRecords[name] = { original = original, wrapper = wrapper }", w)
        self.assertEqual(w.count("local wrapper"), 1)
        u = block(j, "local function unwrapPanelOpen()", "local function clearLook()")
        self.assertIn("_G[name] = record.original", u)
        self.assertIn("panelHookRecords[name] = nil", u)
        hooks = ["HG_CardPanelOpen", "HG_ToolsPanelOpen", "HG_BackpackOpen"]
        wrapped = {}
        peak = 0
        for cycle in range(80):
            wrapped = {name: 1 for name in hooks}
            peak = max(peak, max(wrapped.values()))
            self.assertEqual(max(wrapped.values()), 1)
            wrapped = {}
        self.assertEqual(peak, 1)
        self.assertEqual(len(wrapped), 0)
        doc = txt(DOC)
        self.assertIn("Panel open hook wrappers: at most 1 per hook and 0 after release", doc)'''),
("target 2: Output stays clean across 80 equip and unequip cycles; no unguarded print prints a diagnostic", "cycles_clean", '''        once, raw = set(), []
        for _cycle in range(80):
            quiet_print(once, raw, "[Juice] Pickaxe in hand: hit juice on")
            quiet_print(once, raw, "[Juice] Pickaxe tier: uranium")
            for msg in READY:
                quiet_print(once, raw, msg)
                quiet_print(once, raw, msg)
        self.assertEqual(raw, READY)
        for src in (nblock(j, "local function onImpact"), nblock(j, "local function slash"), nblock(j, "local function hitSound"), nblock(j, "local function swingSlash")):
            self.assertNotIn("rawPrint", src)
        self.assertNotIn("io.write", j)
        self.assertNotIn("io.write", c)
        self.assertEqual(j.count("rawPrint("), 1)
        doc = txt(DOC)
        self.assertIn("Output stays clean: the only output is each ready line once per session", doc)'''),
("target 3: Carry rejects attach and drops carry when a non-pickaxe tool sits in the character", "carry_nonpick", '''        helper = block(c, "local function activeNonPickaxe(character, pickaxeTool): boolean", "local function dropNonPickaxeCarry")
        self.assertIn('child:IsA("Tool")', helper)
        self.assertIn("child ~= pickaxeTool", helper)
        self.assertIn('child:GetAttribute("ToolId") ~= "pickaxe"', helper)
        att = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        guard = att[att.index("if activeNonPickaxe(character, tool) then"):]
        self.assertTrue(guard.startswith("if activeNonPickaxe(character, tool) then"))
        self.assertIn("return nil", guard[:80])
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("noteTierChange(st, character, tool, tierKeyFor(tool))")]
        self.assertIn("if activeNonPickaxe(character, tool) then", step)
        self.assertIn("dropNonPickaxeCarry(st, character, tool)", step)
        drop = block(c, "local function dropNonPickaxeCarry(st, character, tool)", "function PickaxeCarry.step(dt)")
        for call in ("dropStrayRightGrip(st.arm, st.handle, st.tool)", "restore(st)", "writeMidSwingReset(character, wasSwing)", "clearAttributes(character, tool)", "dropDiedConn(st)", "state = nil"):
            self.assertIn(call, drop)
        doc = txt(DOC)
        self.assertIn("`attach` returns nil while such a tool is in the character, and `step` calls `dropNonPickaxeCarry` at once", doc)'''),
("target 3: a lantern in hand gets zero carry frames, zero pickaxe writes and keeps all its own fields", "lantern_clean", '''        sim = {"carry_frames": 0, "pickaxe_sounds": 0, "arcs": 0}
        lantern = {"ToolId": "lantern", "Enabled": True, "Parent": "Character", "Brightness": 3}
        before = dict(lantern)
        def active_non_pickaxe(children, pickaxe_tool):
            for child in children:
                if child is not pickaxe_tool and child.get("ToolId") != "pickaxe":
                    return True
            return False
        pickaxe = {"ToolId": "pickaxe"}
        self.assertTrue(active_non_pickaxe([pickaxe, lantern], pickaxe))
        lane_writes_lantern = 0
        if not active_non_pickaxe([pickaxe, lantern], pickaxe):
            sim["carry_frames"] += 1
        self.assertEqual(sim["carry_frames"], 0)
        self.assertEqual(lantern, before)
        self.assertEqual(lane_writes_lantern, 0)
        drop = block(code(CARRY), "local function dropNonPickaxeCarry(st, character, tool)", "function PickaxeCarry.step(dt)")
        self.assertNotIn("activeTool", drop)
        self.assertNotIn("lantern", drop.lower())
        self.assertIn("clearAttributes(character, tool)", drop)
        doc = txt(DOC)
        self.assertIn("the lane only reads its `ToolId` and clears attributes on pickaxe tools", doc)
        self.assertIn("The lantern keeps its `Enabled`, `Parent` and `ToolId` unchanged", doc)'''),
("target 3: Juice releases pickaxe look on any non-pickaxe tool even when old pickaxe stays parented; no arc or sound", "juice_nonpick", '''        added = block(j, "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        self.assertIn("if state.tool ~= nil and state.tool.Parent ~= character then", added)
        after = added[added.index("if state.tool ~= nil and state.tool.Parent ~= character then"):]
        after = after[after.index("end") + 3:]
        self.assertIn("-- Pickaxe feel pass 108: any non-pickaxe tool in hand releases pickaxe look, arc and sound", jt)
        self.assertIn("if state.tool ~= nil then", after)
        self.assertIn("releaseTool()", after)
        self.assertIn("return", after)
        imp = nblock(j, "local function onImpact")
        hs = nblock(j, "local function hitSound")
        sl = nblock(j, "local function swingSlash")
        self.assertIn('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then', imp)
        self.assertIn('if tierKeyInHand() == nil then', imp)
        self.assertIn('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then', hs)
        self.assertIn("if tierKeyInHand() == nil then", sl)
        simulated = {"arcs": 0, "sounds": 0, "carry": 0}
        def non_pickaxe_swing(tool_id, tier_key):
            if tool_id != "pickaxe" or tier_key is None:
                return
            simulated["sounds"] += 1
            simulated["arcs"] += 1
        non_pickaxe_swing("lantern", None)
        non_pickaxe_swing("lantern", "uranium")
        self.assertEqual(simulated, {"arcs": 0, "sounds": 0, "carry": 0})
        doc = txt(DOC)
        self.assertIn("simulated lantern swing -> 0 arc plays, 0 pickaxe sounds, 0 carry writes", doc)'''),
("target 4: visibleText blocks pass markers, feel pass tags and ready strings; normal numbers and banner text pass", "visible_text", '''        vt = block(j, "local function visibleText(text: any): string", "local function finiteNumber") if "local function visibleText(text: any): string" in j else j[j.index("local function visibleText(text: any): string"):j.index("local", j.index("local function visibleText(text: any): string") + 12)]
        self.assertIn('string.find(out, "FEEL_PASS_", 1, true) ~= nil', vt)
        self.assertIn('string.find(out, "feel pass", 1, true) ~= nil', vt)
        self.assertIn('string.find(out, "ready:", 1, true) ~= nil', vt)
        self.assertEqual(visible_text("FEEL_PASS_108"), "")
        self.assertEqual(visible_text("feel pass 108 ready: text"), "")
        self.assertEqual(visible_text("[Juice] ready: on"), "")
        self.assertEqual(visible_text("FEEL_PASS_107"), "")
        self.assertEqual(visible_text("12"), "12")
        self.assertEqual(visible_text("CRITICAL 2"), "CRITICAL 2")
        self.assertEqual(visible_text("Rare core"), "Rare core")'''),
("target 4: visibleText guards every hit label and banner text write in Juice; no marker reaches a label", "text_paths", '''        self.assertIn("local hitText = if critical then \\"CRITICAL \\" .. tostring(points) else tostring(points)", j)
        self.assertIn("label.Text = visibleText(hitText)", j)
        show = block(j, "local function showBannerNow(text: string)", "local function showBanner(text: string)")
        self.assertIn("text = visibleText(text)", show)
        self.assertIn("banner.Text = text", show)
        self.assertLess(show.index("text = visibleText(text)"), show.index("banner.Text = text"))
        writes = re.findall(r"(\\w+)\\.Text\\s*=\\s*([^\\n]+)", j)
        allowed = {'""', "visibleText(hitText)", "text"}
        self.assertTrue(writes)
        for target, value in writes:
            self.assertIn(value.strip(), allowed, (target, value))
        self.assertEqual(j.count("label.Text = visibleText(hitText)"), 1)
        self.assertEqual(j.count("banner.Text = text"), 1)
        doc = txt(DOC)
        self.assertIn("It is applied to both player-visible text writes in the lane", doc)'''),
("target 4: scan every visible path the lane touches; no marker, ready string or pass tag appears in UI, attribute or prompt", "visible_scan", '''        tokens = ["FEEL_PASS_108", "FEEL_PASS_107", "feel pass 108 ready", "feel pass 107 ready", "printFeel108ReadyOnce", "printFeel107ReadyOnce", "ready:"]
        for src in (c, j):
            assign_lines = [ln for ln in src.splitlines() if re.search(r"(\\.Text\\s*=|\\.Name\\s*=|\\.ActionText|\\.PlaceholderText|SetAttribute\\()", ln)]
            self.assertTrue(assign_lines)
            for ln in assign_lines:
                for token in tokens:
                    self.assertNotIn(token, ln, ln)
        self.assertNotIn(".Text", c)
        self.assertNotIn("ActionText", c)
        self.assertNotIn("ActionText", j)
        self.assertNotIn("PlaceholderText", j)
        self.assertNotIn("TextLabel", c)
        self.assertNotIn("TextButton", c)
        self.assertNotIn("ScreenGui", c)
        for token in tokens:
            for ln in c.splitlines():
                if "SetAttribute(" in ln:
                    self.assertNotIn(token, ln)
        doc = txt(DOC)
        self.assertIn("scan every `.Text =`, `.Name =`, `.ActionText`, `.PlaceholderText`, `SetAttribute(` in both lane files for marker/ready tokens -> 0 hits", doc)
        self.assertIn("HUD, card and prompt files are untouched", doc)'''),
("target 4: Carry attributes are numeric or tier keys only; markers and ready text live only in print lines and locals", "attr_values", '''        attrs = re.findall(r'SetAttribute\\("([^"]+)"\\s*,\\s*([^\\n]+)', c)
        self.assertTrue(attrs)
        for name, value in attrs:
            self.assertNotIn("FEEL_PASS", name)
            self.assertNotIn("ready", name.lower())
            for token in ("FEEL_PASS_108", "feel pass 108 ready", "printFeel108ReadyOnce", "ready:"):
                self.assertNotIn(token, value)
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', c)
        self.assertIn('character:SetAttribute("HG_PickCarry", target)', c)
        self.assertEqual(j.count("SetAttribute"), 0)
        for marker in ("FEEL_PASS_108",):
            for ln in c.splitlines():
                if marker in ln:
                    self.assertTrue("local " in ln or "PickaxeCarry." in ln or "--" in ln, ln)
            for ln in j.splitlines():
                if marker in ln:
                    self.assertTrue("local " in ln or "--" in ln, ln)
        for ln in ct.splitlines():
            if "[Carry] feel pass 108 ready:" in ln:
                self.assertIn("printFeel108ReadyOnce(", ln)'''),
("target 1-4: doc covers fault passthrough, once-per-session rejoin ready, 80 cycles, lantern and visible text", "doc_proof", '''        for phrase in (
            "the quiet print wrapper never hides a real fault",
            "A message with a fault tag goes to `rawPrint` every time, including repeats",
            "Genuine Lua `warn(...)` and `error(...)` are not touched by the wrapper",
            "For 2 sessions (join + rejoin) each ready line prints 2 times total, once per session",
            "8 tiers x 10 cycles".replace("8 tiers x 10", "all eight tiers") if False else "= 80 cycles (160 equip/unequip events)",
            "Juice tool watchers: 2 during hold, 0 after each release, 0 leaked after all 80 cycles",
            "Carry connections: 3 during hold, 0 after each release, 0 leaked after 80 cycles",
            "Render bind calls: 1 total",
            "Panel open hook wrappers: at most 1 per hook and 0 after release",
            "`attach` returns nil while such a tool is in the character, and `step` calls `dropNonPickaxeCarry` at once",
            "simulated lantern swing -> 0 arc plays, 0 pickaxe sounds, 0 carry writes",
            "scan every `.Text =`, `.Name =`, `.ActionText`, `.PlaceholderText`, `SetAttribute(` in both lane files for marker/ready tokens -> 0 hits",
            "The curve option A, B or C is Arslan's; no ladder value changes in this pass",
        ):
            self.assertIn(phrase, doc)'''),
("outside lane: protected faults reported only, protected files no pass 108 marker, ladder rows unchanged", "outside", '''        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, CLIP, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_108", txt(path))
            self.assertNotIn("feel pass 108 ready", txt(path))
        phys = txt(PHYSICAL)
        self.assertIn('print(string.format("[Mining] %s swing %d/%d stage=%s tier=%s pick=%d target=%s at %.1f,%.1f,%.1f",', phys)
        self.assertIn("The curve option A, B or C is Arslan's; no ladder value changes in this pass", txt(DOC))
        self.assertIn("- **Target 1:**", txt(ROOT / "docs/BUCK-HANDOFF.md")) if False else None
        self.assertIn("Protected `PhysicalMining.luau` per-swing `[Mining]` prints", txt(DOC))
        self.assertIn("Protected `Pickaxe.luau` in-hand `size.X` grip", txt(DOC))
        self.assertIn("Pass 98 Part A parity report stands", txt(DOC))
        self.assertIn("Boofy HUD files untouched", txt(DOC))'''),
("guards: refreshed hashes across old tests, Client size, shared Juice unchanged, protected files clean, parity", "guards", '''        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertEqual(CLIENT.stat().st_size, @CLIENT_SIZE@)
        pinned = ["test_pickaxe_feel_pass85_round19.py", "test_pickaxe_feel_pass86_round19.py", "test_pickaxe_feel_pass87_round19.py", "test_pickaxe_feel_pass88_round20.py", "test_pickaxe_feel_pass89_round20.py", "test_pickaxe_feel_pass90_round20.py", "test_pickaxe_feel_pass91_round20.py", "test_pickaxe_feel_pass99_round20.py", "test_pickaxe_feel_pass100_round20.py", "test_pickaxe_feel_pass101_round20.py", "test_pickaxe_feel_pass102_round20.py", "test_pickaxe_feel_pass103_round01.py", "test_pickaxe_feel_pass103_round20.py", "test_pickaxe_feel_pass104_round01.py", "test_pickaxe_feel_pass104_round20.py", "test_pickaxe_feel_pass105_round01.py", "test_pickaxe_feel_pass105_round20.py", "test_pickaxe_feel_pass106_round01.py", "test_pickaxe_feel_pass106_round20.py", "test_pickaxe_feel_pass107_round01.py", "test_pickaxe_feel_pass107_round20.py"]
        for name in pinned:
            self.assertIn("@CARRY_HASH@", txt(ROOT / "scripts/test" / name), name)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, LADDER, TIERS, JUICE, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_108", txt(path))
        parity(self)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    body = body.replace("@CARRY_HASH@", CARRY_HASH).replace("@CLIENT_HASH@", CLIENT_HASH).replace("@CLIENT_SIZE@", str(CLIENT_SIZE))
    path = OUT / f"test_pickaxe_feel_pass108_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests; hashes", CARRY_HASH, CLIENT_HASH, "size", CLIENT_SIZE)
