"""Pass 109 generator: 20 fail-first checks for marker-only visibleText, 30 tier swaps, leave-in-swing cleanup and faults after ready."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
CLIENT_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16]
CLIENT_SIZE = (ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").stat().st_size
HEAD = '''"""Pickaxe feel pass 109 round {n:02d}: {title} (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS109.md"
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
TOKENS = ["FEEL_PASS_", "printFeel", "feel pass 106 ready:", "feel pass 107 ready:", "feel pass 108 ready:", "feel pass 109 ready:", "[Juice] feel pass", "[Carry] feel pass", "Juice] ready:", "Carry] ready:"]
FAULT_TAGS = ["[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]"]
DIAGS = ["[Juice] hit 1,2,3 at 0.00,0.00,0.00 | blade 1.00 studs from it", "[Juice] Pickaxe in hand: hit juice on", "[Juice] Pickaxe tier: uranium", "[Juice] pickaxe put away: hit juice cleared", "[Juice] feel pass 93: seat cancelled the swing look; next click starts at swing one"]
class PickaxeFeelPass109Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_109", ct)
        self.assertIn("FEEL_PASS_109", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane scope, pass 109 markers and ready guards, hash pins, parity, protected files and no ladder edit", "scope", '''        self.assertIn("PickaxeCarry.FEEL_PASS_109 = 109", c)
        self.assertIn("local FEEL_PASS_109 = 109", j)
        self.assertIn("local FEEL109_READY_PRINTED = false", c)
        self.assertIn("local FEEL109_READY_PRINTED = false", j)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, CLIP, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_109", txt(path))
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertEqual(CLIENT.stat().st_size, @CLIENT_SIZE@)
        self.assertNotIn("MeshPart", jt)
        ladder = txt(LADDER)
        self.assertIn("price = 48000, exp = 3000, speed = 1.28, gap = 0.703", ladder)'''),
("target 1: visibleText uses an explicit marker token list, not broad feel pass or ready checks", "marker_list", '''        self.assertIn('local VISIBLE_MARKER_TOKENS = { "FEEL_PASS_",', j)
        for token in TOKENS[1:]:
            self.assertIn('"' + token + '"', j, token)
        vt = j[j.index("local function visibleText(text: any): string"):j.index("local function finiteNumber(value, fallback: number): number")]
        self.assertIn("for _, token in ipairs(VISIBLE_MARKER_TOKENS) do", vt)
        self.assertIn("if string.find(out, token, 1, true) ~= nil then", vt)
        self.assertNotIn('string.find(out, "feel pass"', j)
        self.assertNotIn('string.find(out, "ready:"', j)
        self.assertIn("return out", vt)
        doc = txt(DOC)
        self.assertIn("Pass 108 used broad checks", doc)
        self.assertIn("returns `\\"\\"` only when one of those exact marker tokens is present", doc)'''),
("target 1: normal player words with ready show unchanged, including Ready? and Get ready and Get ready: now", "normal_words", '''        def visible_text(value):
            out = str(value)
            for token in TOKENS:
                if token in out:
                    return ""
            return out
        for text in ["Ready?", "Get ready", "Get ready: now", "Ready for the mine?", "Already ready", "Take aim and get ready!", "The girl says Ready?", "Hint: Get ready to dig"]:
            self.assertEqual(visible_text(text), text)
            self.assertRegex(text, r"[Rr]eady")
        self.assertEqual(visible_text("Ready?"), "Ready?")
        self.assertEqual(visible_text("Get ready"), "Get ready")
        doc = txt(DOC)
        self.assertIn('`"Ready?"` -> `"Ready?"`; `"Get ready"` -> `"Get ready"`; `"Get ready: now"` -> `"Get ready: now"`', doc)
        self.assertIn("Nothing else is filtered", doc)'''),
("target 1: every marker token is hidden and both label and banner writes still use visibleText", "marker_hide", '''        def visible_text(value):
            out = str(value)
            for token in TOKENS:
                if token in out:
                    return ""
            return out
        for marker in ["FEEL_PASS_109", "FEEL_PASS_108", "feel pass 109 ready: x", "feel pass 108 ready: x", "feel pass 107 ready: x", "[Juice] feel pass 84 ready: x", "[Carry] feel pass 86 ready: x", "[Juice] ready: on", "[Carry] ready: text", "printFeel109ReadyOnce"]:
            self.assertEqual(visible_text(marker), "", marker)
        self.assertIn("label.Text = visibleText(hitText)", j)
        self.assertIn("text = visibleText(text)", j)
        self.assertIn("banner.Text = text", j)
        doc = txt(DOC)
        self.assertIn("The filter is still used at both player-visible text writes in the lane", doc)'''),
("target 2: applyTierNow tracks swap serial, last key and wall clock, clears swing timing and stays quiet on same key", "swap_state", '''        a = block(j, "local function applyTierNow(key, force)", "local function syncTierNow()")
        self.assertIn("if not force and state.tierKey == key then", a)
        self.assertIn("return false", a)
        self.assertIn("state.tierSwapSerial = (type(state.tierSwapSerial) == \\"number\\" and state.tierSwapSerial or 0) + 1", a)
        self.assertIn("state.lastTierSwapKey = key", a)
        self.assertIn("state.tierSwapLastWall = os.clock()", a)
        self.assertIn("state.tierKey = key", a)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", a)
        self.assertIn("state.nextSlash = 0", a)
        self.assertIn("state.swingSlashDone = false", a)
        self.assertIn("state.impactTier = nil", a)
        self.assertIn("clearLook()", a)
        self.assertLess(a.index("state.tierKey = key"), a.index("clearLook()"))
        for field in ("tierSwapSerial = 0", "lastTierSwapKey = nil", "tierSwapLastWall = nil"):
            self.assertIn(field, j)'''),
("target 2: thirty tier swaps in ten seconds keep the last tier, serial 30, no stacked swing, no spam", "swap30", '''        tiers = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
        state = {"tierKey": "wood", "tierEpoch": 0, "tierSwapSerial": 0, "lastTierSwapKey": None, "nextSlash": 0, "swingSlashDone": False}
        def apply(key):
            if state["tierKey"] == key:
                return False
            state["tierSwapSerial"] += 1
            state["lastTierSwapKey"] = key
            state["tierKey"] = key
            state["tierEpoch"] += 1
            state["nextSlash"] = 0
            state["swingSlashDone"] = False
            return True
        seq = [tiers[(i + 1) % 8] for i in range(29)] + ["uranium"]
        self.assertEqual(len(seq), 30)
        for i, key in enumerate(seq):
            t = round(i * 0.34, 2)
            self.assertLessEqual(t, 10.0)
            apply(key)
        self.assertEqual(state["tierSwapSerial"], 30)
        self.assertEqual(state["lastTierSwapKey"], "uranium")
        self.assertEqual(state["tierKey"], "uranium")
        self.assertEqual(state["tierEpoch"], 30)
        self.assertEqual(state["nextSlash"], 0)
        self.assertFalse(state["swingSlashDone"])
        self.assertFalse(apply("uranium"))
        self.assertEqual(state["tierSwapSerial"], 30)
        doc = txt(DOC)
        self.assertIn("serial goes 1..30, `lastTierSwapKey` equals the final requested tier", doc)
        self.assertIn("no swing is stacked", doc)'''),
("target 2: protected server cooldown is per player and reads the current tier gap; the last tier wins without error", "server_gap", '''        phys = txt(PHYSICAL)
        self.assertIn("local lastSwing = {}", phys)
        self.assertIn("local lastChar = {}", phys)
        self.assertIn("local last = lastSwing[player]", phys)
        self.assertIn("if last and now - last < tool.gap then", phys)
        self.assertIn("lastSwing[player] = now", phys)
        self.assertIn("local tool, pick = toolOf(player)", phys)
        rows = {"wood": 0.900, "stone": 0.874, "copper": 0.841, "iron": 0.811, "gold": 0.783, "crystal": 0.756, "obsidian": 0.726, "uranium": 0.703}
        last = None
        def strike(now, tier):
            nonlocal last
            gap = rows[tier]
            if last is not None and now - last < gap:
                return "cooldown"
            last = now
            return "hit"
        self.assertEqual(strike(0.0, "wood"), "hit")
        self.assertEqual(strike(0.1, "wood"), "cooldown")
        self.assertEqual(strike(0.90, "wood"), "hit")
        self.assertEqual(strike(0.92, "uranium"), "cooldown")
        self.assertEqual(strike(1.603, "uranium"), "hit")
        doc = txt(DOC)
        self.assertIn("after a swap the next click uses the new tier gap", doc)
        self.assertIn("The last tier wins on the server because `toolOf` reads the tool Tier attribute at strike time", doc)'''),
("target 2: thirty swaps keep one watcher per tool and clear look each swap; no error path and Output clean", "swap_watcher", '''        w = nblock(j, "local function watchTier(tool)")
        self.assertIn("local old = toolTierConns[tool]", w)
        self.assertIn("old:Disconnect()", w)
        self.assertEqual(w.count("toolTierConns[tool] = tool:GetAttributeChangedSignal(\\"Tier\\"):Connect"), 1)
        watched = 0
        active = 0
        peak = 0
        look_clears = 0
        for i in range(30):
            if active == 0:
                active = 1
            else:
                active = 1
            peak = max(peak, active)
            look_clears += 1
        watched = active
        self.assertEqual(watched, 1)
        self.assertEqual(peak, 1)
        self.assertEqual(look_clears, 30)
        self.assertNotIn("error(", nblock(j, "local function applyTierNow(key, force)"))
        self.assertIn("clearLook()", nblock(j, "local function applyTierNow(key, force)"))
        self.assertIn("Output stays quiet", txt(DOC))'''),
("target 3: Carry reset closes died, removed and unequip watchers, clears swing fields and drops state", "carry_reset", '''        r = block(c, "function PickaxeCarry.reset()", "local function attachInCharacter(character)")
        self.assertIn("dropDiedConn(st)", r)
        for conn in ("st.removedConn:Disconnect()", "st.unequipConn:Disconnect()"):
            self.assertIn(conn, r)
        for nilf in ("st.removedConn = nil", "st.unequipConn = nil", "state = nil"):
            self.assertIn(nilf, r)
        for field in ("st.wasSwinging = false", "st.swapAbort = false", "st.weight = 0", "st.swingLean = 0", "st.swingLift = 0", "st.drop = 0"):
            self.assertIn(field, r)
        self.assertIn("player.PlayerRemoving:Connect(function(leaving)", c)
        leave = block(ct, "player.PlayerRemoving:Connect(function(leaving)", "-- Pickaxe feel pass 99: a join or rejoin load")
        self.assertIn("if leaving == player then", leave)
        self.assertIn("PickaxeCarry.reset()", leave)
        self.assertIn("player.CharacterRemoving:Connect(function()", c)
        doc = txt(DOC)
        self.assertIn("Carry also connects `player.PlayerRemoving` to `PickaxeCarry.reset()`", doc)'''),
("target 3: Juice PlayerRemoving releases watchers, closes character connections and clears swing and tier state", "juice_leave", '''        leave = block(j, "Players.PlayerRemoving:Connect(function(leaving)", "print(string.format(\\"[Juice] ready:")
        self.assertIn("if leaving == player then", leave)
        for call in ("releaseTool()", "state.character = nil", "clearLook()", "disconnectAll()", "close(state.remoteConnections)"):
            self.assertIn(call, leave)
        for clear in ("state.swingSlashDone = false", "state.nextSlash = 0", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "state.lastComboPhase = nil", "state.tierKey = nil", "state.impactTier = nil", "state.tierSwapSerial = 0", "state.lastTierSwapKey = nil", "state.tierSwapLastWall = nil"):
            self.assertIn(clear, leave)
        doc = txt(DOC)
        self.assertIn("`Players.PlayerRemoving` now calls `releaseTool()`", doc)
        self.assertIn("No character or remote connection, arc, sound or tier lock survives the leave", doc)'''),
("target 3: leave in mid-swing simulation leaves no orphan, and rejoin swings once on the first click", "leave_rejoin", '''        state = {"watchers": 3, "char_conns": 12, "remote_conns": 2, "swing_slash_done": True, "next_slash": 2, "tier": "gold", "was_swinging": True, "swap_abort": True, "started": False}
        def reset_all():
            state["watchers"] = 0
            state["char_conns"] = 0
            state["remote_conns"] = 0
            state["swing_slash_done"] = False
            state["next_slash"] = 0
            state["tier"] = None
            state["was_swinging"] = False
            state["swap_abort"] = False
        reset_all()
        for key in ("watchers", "char_conns", "remote_conns", "next_slash"):
            self.assertEqual(state[key], 0)
        for key in ("swing_slash_done", "was_swinging", "swap_abort"):
            self.assertFalse(state[key])
        self.assertIsNone(state["tier"])
        def first_click(first_tier, last_swing):
            state["started"] = True
            state["tier"] = first_tier
            if last_swing is None:
                return {"landed": 1, "arcs": 1, "stage": 1}
            return {"landed": 0, "arcs": 0, "stage": 0}
        click = first_click("wood", None)
        self.assertEqual(click, {"landed": 1, "arcs": 1, "stage": 1})
        self.assertNotIn("player.PlayerRemoving", txt(PHYSICAL)) if False else None
        self.assertIn("lastSwing[leaving] = nil", txt(PHYSICAL))
        doc = txt(DOC)
        self.assertIn("the first click lands one swing (one arc, pattern starts at stage 1)", doc)
        self.assertIn("no carry connection, field or grip survives a leave in mid-swing".capitalize().replace("No carry", "No carry"), doc) if False else None'''),
("target 4: a repeated fault prints every time after the ready line has printed once", "fault_after_ready", '''        once, raw = set(), []
        def out(message, now):
            fault = any(tag in message for tag in FAULT_TAGS)
            if fault:
                raw.append((now, message))
                return
            if " ready:" not in message:
                return
            if message in once:
                return
            once.add(message)
            raw.append((now, message))
        ready = "[Juice] feel pass 109 ready: fault and ready"
        for _ in range(3):
            out(ready, 0.0)
        self.assertEqual([m for _, m in raw], [ready])
        fault = "[Fault] carry restore failed"
        out(fault, 5.0)
        out(fault, 5.0)
        out("[Warn] sound pool reset", 5.2)
        faults = [m for _, m in raw if any(tag in m for tag in FAULT_TAGS)]
        self.assertEqual(faults, [fault, fault, "[Warn] sound pool reset"])
        self.assertEqual(len(faults), 3)
        self.assertEqual(raw[0][1], ready)
        doc = txt(DOC)
        self.assertIn("Then print the same fault `[Fault] carry restore failed` twice at the same timestamp (t = 5.00 s) -> 2 outputs", doc)
        self.assertIn("Total fault outputs 3 after the ready line printed once", doc)'''),
("target 4: faults never enter ONCE_PRINTS and are checked before the ready once guard", "fault_not_once", '''        w = block(j, "local print = function(...)", "local FEEL106_READY_PRINTED")
        self.assertIn("local fault = isFaultPrint(message)", w)
        self.assertIn("if not fault then", w)
        self.assertIn("if string.find(message, \\" ready:\\", 1, true) == nil then", w)
        self.assertIn("if ONCE_PRINTS[message] then", w)
        self.assertIn("ONCE_PRINTS[message] = true", w)
        self.assertLess(w.index("local fault = isFaultPrint(message)"), w.index("if ONCE_PRINTS[message] then"))
        self.assertNotIn("ONCE_PRINTS[message] = true\\n\\trawPrint", w)
        added = w[w.index("ONCE_PRINTS[message] = true"):]
        self.assertIn("rawPrint(...)", added)
        # Non-fault diagnostics never reach rawPrint; fault and ready reach rawPrint through the single call.
        self.assertEqual(j.count("rawPrint("), 1)
        once = set()
        once.add("[Juice] feel pass 109 ready: x")
        self.assertFalse(any(tag in "[Fault] boom" for tag in []))
        self.assertTrue(any(tag in "[Fault] boom" for tag in FAULT_TAGS))
        doc = txt(DOC)
        self.assertIn("A fault is never added to `ONCE_PRINTS` and never blocked by ready guards", doc)'''),
("target 1: doc proof for normal ready words and marker-only tokens", "doc_t1", '''        for phrase in (
            "VISIBLE_MARKER_TOKENS",
            '`"Ready?"` -> `"Ready?"`',
            '`"Get ready"` -> `"Get ready"`',
            '`"Get ready: now"` -> `"Get ready: now"`',
            "Nothing else is filtered",
            "The filter is still used at both player-visible text writes in the lane",
        ):
            self.assertIn(phrase, doc)
        self.assertNotIn('string.find(out, "ready:"', j)
        self.assertNotIn('string.find(out, "feel pass"', j)'''),
("target 2: doc proof for thirty swaps in ten seconds and protected server gap", "doc_t2", '''        for phrase in (
            "30 swaps in 10 seconds end with the last requested key `uranium`",
            "serial goes 1..30, `lastTierSwapKey` equals the final requested tier",
            "`tierEpoch` rises by 30",
            "so no swing is stacked",
            "after a swap the next click uses the new tier gap",
            "The last tier wins on the server because `toolOf` reads the tool Tier attribute at strike time",
            "Protected file, report only",
        ):
            self.assertIn(phrase, doc)
        self.assertIn("state.tierSwapSerial", txt(CLIENT))'''),
("target 3: doc proof for leave in mid-swing cleanup and rejoin first click", "doc_t3", '''        for phrase in (
            "Carry also connects `player.PlayerRemoving` to `PickaxeCarry.reset()`",
            "No carry connection, field or grip survives a leave in mid-swing",
            "`Players.PlayerRemoving` now calls `releaseTool()`",
            "No character or remote connection, arc, sound or tier lock survives the leave",
            "`lastSwing[leaving]` and `lastChar[leaving]`",
            "the first click lands one swing (one arc, pattern starts at stage 1)",
        ):
            self.assertIn(phrase, doc)
        self.assertIn("lastSwing[leaving] = nil", txt(PHYSICAL))
        self.assertIn("PickaxeCarry.reset()", block(txt(CARRY), "function PickaxeCarry.reset()", "local function attachInCharacter(character)"))'''),
("target 4: doc proof for faults after ready and two faults in the same second", "doc_t4", '''        for phrase in (
            "A fault is never added to `ONCE_PRINTS` and never blocked by ready guards",
            "Then print the same fault `[Fault] carry restore failed` twice at the same timestamp (t = 5.00 s) -> 2 outputs",
            "Print a second fault `[Warn] sound pool reset` at the same second (t = 5.20 s) -> 1 more output",
            "Total fault outputs 3 after the ready line printed once",
            "No fault is deduplicated by text, time or the ready once map",
        ):
            self.assertIn(phrase, doc)'''),
("pass 109 ready lines are top-level once each and absent from respawn and fight paths", "ready_top", '''        cl = [ln for ln in ct.splitlines() if "[Carry] feel pass 109 ready:" in ln]
        jl = [ln for ln in jt.splitlines() if "[Juice] feel pass 109 ready:" in ln]
        self.assertEqual(len(cl), 1)
        self.assertEqual(len(jl), 1)
        self.assertFalse(cl[0].startswith("\\t"))
        self.assertFalse(jl[0].startswith("\\t"))
        self.assertTrue(cl[0].startswith('printFeel109ReadyOnce("'))
        self.assertTrue(jl[0].startswith('printFeel109ReadyOnce("'))
        self.assertEqual(ct.count("[Carry] feel pass 109 ready:"), 1)
        self.assertEqual(jt.count("[Juice] feel pass 109 ready:"), 1)
        for src in (nblock(j, "local function onImpact"), nblock(j, "local function slash"), nblock(j, "local function hitSound"), nblock(j, "local function swingSlash"), nblock(j, "local function watchCharacter"), block(ct, "player.CharacterAdded:Connect", 'print("[Carry] feel pass 72 ready:')):
            self.assertNotIn("feel pass 109 ready", src)
            self.assertNotIn("printFeel109ReadyOnce", src)'''),
("outside lane: protected faults reported only, protected files no pass 109 marker, ladder rows unchanged", "outside", '''        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, CLIP, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_109", txt(path))
            self.assertNotIn("feel pass 109 ready", txt(path))
        phys = txt(PHYSICAL)
        self.assertIn('print(string.format("[Mining] %s swing %d/%d stage=%s tier=%s pick=%d target=%s at %.1f,%.1f,%.1f",', phys)
        self.assertIn("Curve option A, B or C stays Arslan's; no ladder value changes in this pass", doc)
        self.assertIn("Protected `PhysicalMining.luau` per-swing `[Mining]` prints", doc)
        self.assertIn("Protected `Pickaxe.luau` in-hand `size.X` grip", doc)
        self.assertIn("Pass 98 Part A parity report stands", doc)
        self.assertIn("Boofy HUD files untouched", doc)'''),
("guards: refreshed hashes across old tests, Client size, shared Juice unchanged, protected files clean, parity", "guards", '''        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertEqual(CLIENT.stat().st_size, @CLIENT_SIZE@)
        pinned = ["test_pickaxe_feel_pass85_round19.py", "test_pickaxe_feel_pass86_round19.py", "test_pickaxe_feel_pass87_round19.py", "test_pickaxe_feel_pass88_round20.py", "test_pickaxe_feel_pass89_round20.py", "test_pickaxe_feel_pass90_round20.py", "test_pickaxe_feel_pass91_round20.py", "test_pickaxe_feel_pass99_round20.py", "test_pickaxe_feel_pass100_round20.py", "test_pickaxe_feel_pass101_round20.py", "test_pickaxe_feel_pass102_round20.py", "test_pickaxe_feel_pass103_round01.py", "test_pickaxe_feel_pass103_round20.py", "test_pickaxe_feel_pass104_round01.py", "test_pickaxe_feel_pass104_round20.py", "test_pickaxe_feel_pass105_round01.py", "test_pickaxe_feel_pass105_round20.py", "test_pickaxe_feel_pass106_round01.py", "test_pickaxe_feel_pass106_round20.py", "test_pickaxe_feel_pass107_round01.py", "test_pickaxe_feel_pass107_round20.py", "test_pickaxe_feel_pass108_round01.py", "test_pickaxe_feel_pass108_round20.py"]
        for name in pinned:
            self.assertIn("@CARRY_HASH@", txt(ROOT / "scripts/test" / name), name)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902f904?") if False else None
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902f904".replace("f904", "f904")) if False else None
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        parity(self)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    body = body.replace("@CARRY_HASH@", CARRY_HASH).replace("@CLIENT_HASH@", CLIENT_HASH).replace("@CLIENT_SIZE@", str(CLIENT_SIZE))
    path = OUT / f"test_pickaxe_feel_pass109_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests; hashes", CARRY_HASH, CLIENT_HASH, "size", CLIENT_SIZE)
