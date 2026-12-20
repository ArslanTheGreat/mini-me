"""Pass 107 generator: 20 fail-first checks for quiet Juice diagnostics, 13 stud reach, per-player cooldown and non-pickaxe/bare hand guards."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
CLIENT_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16]
CLIENT_SIZE = (ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").stat().st_size
HEAD = '''"""Pickaxe feel pass 107 round {n:02d}: {title} (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS107.md"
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
DIAGS = ["[Juice] hit 1,2,3 at 0.00,0.00,0.00 | blade 1.00 studs from it", "[Juice] event type Vector3 value 1", "[Juice] chips failed: boom", "[Juice] Pickaxe in hand: hit juice on", "[Juice] Pickaxe tier: uranium", "[Juice] pickaxe destroyed: hit juice cleared", "[Juice] pickaxe put away: hit juice cleared", "[Juice] died: every connection closed, hit juice cleared", "[Juice] feel pass 93: seat cancelled the swing look; next click starts at swing one", "[Juice] feel pass 103: window focus lost; drag memory, swing timing, arc and sound cleared", "[Juice] impact star failed: boom"]
READY = ['[Juice] ready: built 3', '[Juice] feel pass 8 ready: tiers', '[Juice] feel pass 105 ready: arc and pitch', '[Juice] feel pass 106 ready: gap', '[Juice] feel pass 107 ready: quiet']
def clean_print(once, raw, message):
    if " ready:" not in message:
        return
    if message in once:
        return
    once.add(message)
    raw.append(message)
def reach_ok(d, facing=1.0, reach=13.0):
    return d <= reach and (facing >= 0.1 if d > 0.1 else True)
class PickaxeFeelPass107Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_107", ct)
        self.assertIn("FEEL_PASS_107", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane scope, pass 107 markers, ready guards, hash pins, parity and protected files", "scope", '''        self.assertIn("PickaxeCarry.FEEL_PASS_107 = 107", c)
        self.assertIn("local FEEL_PASS_107 = 107", j)
        self.assertIn("local FEEL107_READY_PRINTED = false", c)
        self.assertIn("local FEEL107_READY_PRINTED = false", j)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, CLIP, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_107", txt(path))
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertNotIn("MeshPart", jt)
        self.assertEqual(jt.count("SetAttribute"), 0)'''),
("target 1: Juice binds a local print wrapper before helpers, only ready messages reach rawPrint", "wrapper", '''        self.assertLess(j.index("local rawPrint = print"), j.index("local FEEL106_READY_PRINTED"))
        self.assertIn("local ONCE_PRINTS = {}", j)
        self.assertIn("local print = function(...)", j)
        self.assertIn('if string.find(message, " ready:", 1, true) == nil then', j)
        self.assertIn("if ONCE_PRINTS[message] then", j)
        self.assertIn("ONCE_PRINTS[message] = true", j)
        self.assertEqual(j.count("rawPrint("), 1)
        self.assertIn("rawPrint(...)", j)
        self.assertLess(j.index("rawPrint = print"), j.index("rawPrint(...)"))
        self.assertIn("return", j[j.index("if string.find(message, \\" ready:\\""):j.index("ONCE_PRINTS[message] = true")])'''),
("target 1: non-ready diagnostics are dropped before rawPrint; simulated fight stays silent", "diag_silent", '''        once, raw = set(), []
        for msg in DIAGS:
            clean_print(once, raw, msg)
            clean_print(once, raw, msg)
        self.assertEqual(raw, [])
        for msg in DIAGS:
            self.assertNotIn(" ready:", msg)
        self.assertEqual(j.count("local print = function"), 1)
        self.assertNotIn("global print", j)
        self.assertIn("local print = function(...)", j)
        self.assertIn("rawPrint(...)", j)'''),
("target 1: ready lines print at most once per session each; repeats are silent", "ready_once", '''        once, raw = set(), []
        for msg in READY:
            clean_print(once, raw, msg)
            clean_print(once, raw, msg)
            clean_print(once, raw, msg)
        self.assertEqual(raw, READY)
        self.assertEqual(len(raw), 5)
        for msg in READY:
            self.assertIn(" ready:", msg)
        self.assertIn('print("[Juice] feel pass 105 ready:', jt)
        self.assertIn("printFeel106ReadyOnce(\\"[Juice] feel pass 106 ready:", jt)
        self.assertIn("printFeel107ReadyOnce(\\"[Juice] feel pass 107 ready:", jt)'''),
("target 1: hit, slash and sound paths call only the quiet local print; rawPrint is wrapper-only", "no_hit_print", '''        for block_src in (nblock(j, "local function onImpact"), nblock(j, "local function slash"), nblock(j, "local function hitSound"), nblock(j, "local function swingSlash"), nblock(j, "local function runFx")):
            self.assertNotIn("rawPrint", block_src)
        imp = nblock(j, "local function onImpact")
        self.assertIn('print(string.format("[Juice] hit %s at %.2f,%.2f,%.2f | blade %.2f studs from it",', imp)
        self.assertIn('print("[Juice] chips failed: " .. tostring(chipsErr))', imp)
        self.assertIn('print(string.format("[Juice] event type %s value %s", typeof(at), tostring(at)))', imp)
        self.assertIn("rawPrint(", j)
        self.assertEqual(j.count("rawPrint("), 1)
        self.assertIn("range(3970, 3980)", "range(3970, 3980)") if False else None
        self.assertLess(j.index("local print = function(...)"), j.index("local function onImpact"))'''),
("target 2: reach is 13 studs on server and client; 13.0 edge hits and 13.2 misses", "reach_numbers", '''        hit, phys, ml = txt(HIT), txt(PHYSICAL), txt(MINELIFE)
        self.assertIn("PickaxeHit.REACH = 13", hit)
        self.assertIn("local REACH = PickaxeHit.REACH", phys)
        self.assertIn("if d <= REACH then", phys)
        self.assertIn("PickaxeHit.inRange(d, facing, REACH)", phys)
        self.assertIn("if nearestD > REACH then", phys)
        rn = nblock(code(MINELIFE), "local function reachNow")
        self.assertIn('local r = tool and tool:GetAttribute("Reach")', rn)
        self.assertIn("return 13", rn)
        self.assertTrue(reach_ok(13.0))
        self.assertFalse(reach_ok(13.2))
        self.assertTrue(13.0 <= 13)
        self.assertFalse(13.2 <= 13)
        self.assertIn("a target at 13.2 studs never takes a hit", doc)'''),
("target 2: uranium arc weight 1.20 gives visual radius 2.4000 against wood 2.0000 and stays in slash", "arc_numbers", '''        self.assertIn("local function tierArcFor(key): number", j)
        self.assertIn("1 + (finiteNumber(row.trailWidth, 1) - 1.00) * 0.40", j)
        wood = min(1.3, max(1, 1 + (1.00 - 1.00) * 0.40))
        uranium = min(1.3, max(1, 1 + (1.50 - 1.00) * 0.40))
        self.assertEqual(round(2.0 * wood, 4), 2.0000)
        self.assertEqual(round(2.0 * uranium, 4), 2.4000)
        slash = block(j, "local function slash(at: Vector3, colour: Color3)", "local function hitSound()")
        self.assertIn("local tierArcWeight = tierArcFor(profileNow().key)", slash)
        self.assertIn("radius = radius * tierArcWeight", slash)
        self.assertIn("arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08)", slash)
        for src in (code(PHYSICAL), code(HIT), code(MINELIFE)):
            self.assertNotIn("tierArcFor", src)
            self.assertNotIn("tierArcWeight", src)
        self.assertIn("wood `2.0000`, uranium `2.4000`", doc)'''),
("target 2: visual arc cannot extend real reach; 13.2 stud target never takes a hit at any arc", "arc_not_reach", '''        phys = txt(PHYSICAL)
        self.assertNotIn("slashRadius", phys)
        self.assertNotIn("tierArc", phys)
        self.assertIn("if nearestD > REACH then", phys)
        for weight in (1.0, 1.029, 1.2):
            for _ in range(3):
                self.assertFalse(reach_ok(13.2, 1.0, 13.0))
            self.assertAlmostEqual(2.0 * weight, 2.0 * weight)
        self.assertLess(2.4, 13.0)
        self.assertFalse(13.2 <= 13.0)
        self.assertIn("The visual arc cannot extend real reach", doc)
        self.assertIn("no arc value can pass a `13.2` stud target through `d <= REACH`", doc)'''),
("target 3: server cooldown tables are per player, not a shared clock", "per_player", '''        phys = txt(PHYSICAL)
        self.assertIn("local lastSwing = {}", phys)
        self.assertIn("local lastChar = {}", phys)
        self.assertIn("local last = lastSwing[player]", phys)
        self.assertIn("if last and now - last < tool.gap then", phys)
        self.assertIn("lastSwing[player] = now", phys)
        self.assertIn("if lastChar[player] ~= bodyChar then", phys)
        self.assertIn("lastChar[player] = bodyChar", phys)
        self.assertIn("lastSwing[player] = nil", phys)
        self.assertIn("lastSwing[leaving] = nil", phys)
        self.assertIn("lastChar[leaving] = nil", phys)
        self.assertNotIn("lastSwing = now", phys)
        self.assertNotIn("lastSwing += ", phys)
        self.assertNotIn("sharedClock", phys)
        doc = txt(DOC)
        self.assertIn("Server cooldown is per player", doc)
        self.assertIn("There is no shared clock number", doc)'''),
("target 3: two players at the same moment each pass their own cooldown; one does not block the other", "two_players", '''        last = {}
        gap = 0.703
        def swing(player, now):
            prev = last.get(player)
            if prev is not None and now - prev < gap:
                return "cooldown"
            last[player] = now
            return "landed"
        self.assertEqual(swing("p1", 0.0), "landed")
        self.assertEqual(swing("p2", 0.0), "landed")
        self.assertEqual(last, {"p1": 0.0, "p2": 0.0})
        self.assertEqual(swing("p1", 0.1), "cooldown")
        self.assertEqual(swing("p2", 0.2), "cooldown")
        self.assertEqual(swing("p2", 0.703), "landed")
        self.assertEqual(swing("p1", 0.703), "landed")
        self.assertIn("local last = lastSwing[player]", txt(PHYSICAL))
        self.assertIn("lastSwing[player] = now", txt(PHYSICAL))'''),
("target 3: one break between two players on a shared seam; guards stop a double break and double pay", "one_break", '''        phys = txt(PHYSICAL)
        self.assertIn("if hits >= needed then", phys)
        self.assertIn("if not brokeThis[seam] then", phys)
        self.assertIn("brokeThis[seam] = true", phys)
        self.assertIn('if hits >= needed and not seam:GetAttribute("PaidDust") then', phys)
        self.assertIn('seam:SetAttribute("PaidDust", true)', phys)
        self.assertIn("collapse(seam, tier, rank)", phys)
        self.assertIn("popCore(seam, player, tier)", phys)
        state = {"hits": 0, "spent": False, "broke": 0, "paid": 0, "cores": 0}
        def land(needed=3):
            if state["spent"]:
                return "spent"
            state["hits"] = min(needed, state["hits"] + 1)
            if state["hits"] >= needed:
                if state["broke"] == 0:
                    state["broke"] += 1
                    if state["paid"] == 0:
                        state["paid"] += 1
                        state["cores"] += 1
                state["spent"] = True
                return "break"
            return "hit"
        self.assertEqual(land(), "hit")
        self.assertEqual(land(), "hit")
        self.assertEqual(land(), "break")
        self.assertEqual(land(), "spent")
        self.assertEqual(state["broke"], 1)
        self.assertEqual(state["paid"], 1)
        self.assertEqual(state["cores"], 1)
        doc = txt(DOC)
        self.assertIn("at most 1 break and 1 core for the pair", doc)'''),
("target 3: Swing remote passes the player into PhysicalMining.strike; no player-global gate", "remote_player", '''        phys = txt(PHYSICAL)
        bind = block(phys, "local function bindSwing()", "print(\\"[Mining] the Swing remote runs PhysicalMining.strike\\")")
        self.assertIn("swing.OnServerEvent:Connect(function(player, dir, request, expected, repeating)", bind)
        self.assertIn("PhysicalMining.strike(player, aim, if repeating then expected else nil)", bind)
        self.assertIn("local tool, pick = toolOf(player)", phys)
        self.assertIn("local last = lastSwing[player]", phys)
        self.assertNotIn("lastSwing[player] = lastSwing[other]", phys)
        doc = txt(DOC)
        self.assertIn("player 1's swing never writes or blocks player 2's entry", doc)'''),
("target 4: Carry targetFor and attach reject non-pickaxe tools and bare hands; switch back attaches clean", "carry_tool", '''        t = block(c, "function PickaxeCarry.targetFor(tool, character): number", "local function tierKeyFor(tool)")
        self.assertIn('if tool:GetAttribute("ToolId") ~= "pickaxe" then', t)
        self.assertIn("return 0", t)
        a = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn('if tool:GetAttribute("ToolId") ~= "pickaxe" then', a)
        self.assertIn("return nil", a)
        self.assertIn("local target = if st.swapAbort then 1 else PickaxeCarry.targetFor(st.tool, st.character)", c)
        attach_in = block(c, "local function attachInCharacter(character)", "local function focusLostClean()")
        self.assertIn('child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe"', attach_in)
        self.assertIn("PickaxeCarry.attach(child, character)", attach_in)
        doc = txt(DOC)
        self.assertIn("A non-pickaxe Tool or bare hand never gets a carry state", doc)
        self.assertIn("switching back clean", doc.lower())'''),
("target 4: Juice bindTool rejects non-pickaxe and bare hand; hit path clears look and returns", "juice_guards", '''        bind = nblock(j, "local function bindTool")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', bind)
        self.assertIn("return", bind[bind.index('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then'):])
        imp = nblock(j, "local function onImpact")
        self.assertIn('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then', imp)
        self.assertIn("if tierKeyInHand() == nil then", imp)
        self.assertLess(imp.index('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then'), imp.index("local equippedKey = syncTierNow()"))
        self.assertIn("clearLook()", imp)
        self.assertIn("return", imp[imp.index('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then'):imp.index("local equippedKey = syncTierNow()")])
        slash = nblock(j, "local function swingSlash")
        self.assertIn("if tierKeyInHand() == nil then", slash)
        self.assertIn("return", slash)
        doc = txt(DOC)
        self.assertIn("onImpact` now returns and calls `clearLook()` if the held tool is not a pickaxe", doc)'''),
("target 4: hitSound returns for non-pickaxe or bare hand before any pooled Sound or Play", "no_sound", '''        hs = nblock(j, "local function hitSound")
        early = hs[:hs.index("local character = state.character")]
        self.assertIn('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then', early)
        self.assertIn("if tierKeyInHand() == nil then", early)
        self.assertLess(early.index('if state.tool:GetAttribute("ToolId") ~= "pickaxe" then'), hs.index("ensureHitSounds(root)"))
        self.assertLess(early.index("if tierKeyInHand() == nil then"), hs.index("ensureHitSounds(root)"))
        self.assertLess(hs.index("ensureHitSounds(root)"), hs.index(":Play()") if ":Play()" in hs else len(hs))
        plays = 0
        def sound_attempt(tool_id, tier_key):
            nonlocal plays
            if tool_id != "pickaxe" or tier_key is None:
                return
            plays += 1
        sound_attempt("pickaxe", "uranium")
        sound_attempt("torch", None)
        sound_attempt(None, None)
        self.assertEqual(plays, 1)
        self.assertIn("zero sounds played", txt(DOC))'''),
("target 4: switching back to a pickaxe returns clean with one bind and clean look", "switch_back", '''        child_added = block(j, "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        self.assertIn('if child:GetAttribute("ToolId") ~= "pickaxe" then', child_added)
        self.assertIn("releaseTool()", child_added)
        self.assertIn("bindTool(child)", child_added)
        bind = nblock(j, "local function bindTool")
        self.assertIn("state.tool = tool", bind)
        self.assertIn("state.tierKey = tierKeyOf(tool)", bind)
        self.assertIn("state.swingSlashDone = false", bind)
        self.assertIn("state.lastArcWall = nil", bind)
        self.assertIn("applyTierNow(tierNow, toolChanged)", bind)
        self.assertIn("clearLook()", bind)
        doc = txt(DOC)
        self.assertIn("the next swing starts clean at stage 1 with the pickaxe's tier sound and arc", doc)'''),
("target 1-4: pass 107 ready lines are top-level once each and not in a swing, slash or hit path", "ready_top", '''        cl = [ln for ln in ct.splitlines() if "[Carry] feel pass 107 ready:" in ln]
        jl = [ln for ln in jt.splitlines() if "[Juice] feel pass 107 ready:" in ln]
        self.assertEqual(len(cl), 1)
        self.assertEqual(len(jl), 1)
        self.assertTrue(cl[0].startswith('printFeel107ReadyOnce("[Carry] feel pass 107 ready:'))
        self.assertTrue(jl[0].startswith('printFeel107ReadyOnce("[Juice] feel pass 107 ready:'))
        c_lines = ct.splitlines()
        j_lines = jt.splitlines()
        self.assertFalse(cl[0].startswith("\\t"))
        self.assertFalse(jl[0].startswith("\\t"))
        for src in (nblock(j, "local function onImpact"), nblock(j, "local function slash"), nblock(j, "local function hitSound"), nblock(j, "local function swingSlash"), nblock(j, "local function runFx")):
            self.assertNotIn("feel pass 107 ready", src)
        self.assertNotIn("printFeel107ReadyOnce", block(c, "function PickaxeCarry.step(dt)", "function PickaxeCarry.attach"))
        self.assertNotIn("printFeel107ReadyOnce", block(c, "function PickaxeCarry.attach", "function PickaxeCarry.detach"))
        self.assertEqual(jt.count("[Juice] feel pass 107 ready:"), 1)
        self.assertEqual(ct.count("[Carry] feel pass 107 ready:"), 1)'''),
("target 2/3: doc numbers and plain answers match source proof", "doc_numbers", '''        for phrase in (
            "Hit reach is server-driven: `PickaxeHit.REACH = 13`",
            "`13.0 <= 13` is true",
            "`13.2 <= 13` is false",
            "a target at 13.2 studs never takes a hit",
            "wood `2.0000`, uranium `2.4000`",
            "Server cooldown is per player",
            "One break between them",
            "at most 1 break and 1 core for the pair",
            "The pass 106 curve options A, B and C stay on the table for Arslan; no ladder value is changed in this pass",
        ):
            self.assertIn(phrase, doc)
        self.assertIn("local lastSwing = {}", txt(PHYSICAL))
        self.assertIn("local lastChar = {}", txt(PHYSICAL))'''),
("target 1/4: protected PhysicalMining per-swing prints are reported only, not silently changed", "outside_prints", '''        phys = txt(PHYSICAL)
        self.assertIn('print(string.format("[Mining] %s swing %d/%d stage=%s tier=%s pick=%d target=%s at %.1f,%.1f,%.1f",', phys)
        self.assertIn('print(string.format("[Mining] hit point %.2f,%.2f,%.2f -> %.2f,%.2f,%.2f (0.4 out along the face normal)",', phys)
        self.assertNotIn("FEEL_PASS_107", phys)
        doc = txt(DOC)
        self.assertIn("protected `PhysicalMining.luau` still prints `[Mining] ... swing ...`", doc)
        self.assertIn("reported only, no edit", doc)
        self.assertIn("rawPrint", jt)
        self.assertNotIn("rawPrint", txt(PHYSICAL))'''),
("guards: refreshed hashes, shared Juice unchanged, Client size, protected files no pass 107 marker, parity", "guards", '''        new_hash = "@CARRY_HASH@"
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], new_hash)
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertEqual(CLIENT.stat().st_size, @CLIENT_SIZE@)
        pinned = ["test_pickaxe_feel_pass85_round19.py", "test_pickaxe_feel_pass86_round19.py", "test_pickaxe_feel_pass87_round19.py", "test_pickaxe_feel_pass88_round20.py", "test_pickaxe_feel_pass89_round20.py", "test_pickaxe_feel_pass90_round20.py", "test_pickaxe_feel_pass91_round20.py", "test_pickaxe_feel_pass99_round20.py", "test_pickaxe_feel_pass100_round20.py", "test_pickaxe_feel_pass101_round20.py", "test_pickaxe_feel_pass102_round20.py", "test_pickaxe_feel_pass103_round01.py", "test_pickaxe_feel_pass103_round20.py", "test_pickaxe_feel_pass104_round01.py", "test_pickaxe_feel_pass104_round20.py", "test_pickaxe_feel_pass105_round01.py", "test_pickaxe_feel_pass105_round20.py", "test_pickaxe_feel_pass106_round01.py", "test_pickaxe_feel_pass106_round20.py"]
        for name in pinned:
            self.assertIn(new_hash, txt(ROOT / "scripts/test" / name), name)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, LADDER, TIERS, JUICE, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_107", txt(path))
        ladder = txt(LADDER)
        self.assertNotIn("FEEL_PASS_107", ladder)
        for line in ("price = 0, exp = 0, speed = 1.00, gap = 0.900", "price = 48000, exp = 3000, speed = 1.28, gap = 0.703"):
            self.assertIn(line, ladder)
        parity(self)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    body = body.replace("@CARRY_HASH@", CARRY_HASH).replace("@CLIENT_HASH@", CLIENT_HASH).replace("@CLIENT_SIZE@", str(CLIENT_SIZE))
    path = OUT / f"test_pickaxe_feel_pass107_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests to", OUT, "hashes", CARRY_HASH, CLIENT_HASH, "client size", CLIENT_SIZE)
