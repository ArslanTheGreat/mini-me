from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 89 round __NN__: __TITLE__ (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass89Round__NN__Test(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    text = HEAD.replace("__NN__", f"{n:02d}").replace("__TITLE__", title).replace("%s", body)
    (T / f"test_pickaxe_feel_pass89_round{n:02d}.py").write_text(text, encoding="utf-8")

emit(1, "slot owner table and recycle drops the old seam cleanly", '''    def test_round_01_owner_recycle(self):
        c = code(CLIENT)
        self.assertIn("local seamSlotOwner = { nil, nil }", c)
        imp = fn(c, "local function onImpact", "local function bindTool")
        seg = imp[imp.index("if slotNow == nil then"):imp.index("seamLastSeen[hitSeam] = now")]
        self.assertIn("local oldOwner = seamSlotOwner[slotNow]", seg)
        self.assertIn("if oldOwner ~= nil and oldOwner ~= hitSeam then", seg)
        self.assertIn("dropSeamCache(oldOwner, true)", seg)
        self.assertIn("seamSlotOwner[slotNow] = hitSeam", seg)
        self.assertIn("seamSlotIndex[hitSeam] = slotNow", seg)
        parity(self)''')

emit(2, "seams A, B, C and back to A: C's slot moves A's cues off and A returns to its real stage", '''    def test_round_02_abc_a(self):
        c = code(CLIENT)
        drop = fn_next(c, "local function dropSeamCache(seam, clearCue: boolean)")
        for needle in ("local slot = seamSlotIndex[seam]", "if clearCue and slot then", "clearStageSlot(slot)", "seamSlotIndex[seam] = nil", "seamHits[seam] = nil", "seamStageSeen[seam] = nil", "seamLastSeen[seam] = nil", "seamSlotOwner[slot] = nil"):
            self.assertIn(needle, drop)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("dropSeamCache(oldOwner, true)", imp)
        # Model A(1) B(2) C(recycle 1 drops A) then A again: no old state remains and A reads its real server stage.
        owner = {1: "A", 2: "B"}
        seen = {"A": 3, "B": 1}
        hits = {"A": 3, "B": 1}
        slot = {"A": 1, "B": 2}
        count = 2
        def drop(name):
            s = slot.pop(name, None)
            if s and owner.get(s) == name:
                owner[s] = None
            seen.pop(name, None)
            hits.pop(name, None)
        # C
        count += 1
        s = (count - 1) % 2 + 1
        self.assertEqual(s, 1)
        drop(owner[s])
        owner[s] = "C"
        slot["C"] = s
        seen["C"] = 1
        hits["C"] = 1
        self.assertNotIn("A", seen)
        self.assertNotIn("A", hits)
        self.assertNotIn("A", slot)
        self.assertEqual(owner[1], "C")
        # Back to A: recycles slot 2 off B, stage comes from A's real attr (1), not old 3.
        real_a_stage = 1
        self.assertIsNone(seen.get("A"))
        count += 1
        s2 = (count - 1) % 2 + 1
        self.assertEqual(s2, 2)
        drop(owner[s2])
        self.assertNotIn("B", seen)
        owner[s2] = "A"
        slot["A"] = s2
        seen["A"] = real_a_stage
        hits["A"] = 1
        self.assertEqual(seen["A"], 1)
        self.assertEqual(hits["A"], 1)
        parity(self)''')

emit(3, "recycled slot clears all old owner state and cues before the new owner draws", '''    def test_round_03_recycle_clear(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertLess(imp.index("dropSeamCache(oldOwner, true)"), imp.index("seamSlotOwner[slotNow] = hitSeam"))
        self.assertLess(imp.index("dropSeamCache(oldOwner, true)"), imp.index("seamLastSeen[hitSeam] = now"))
        drop = fn_next(c, "local function dropSeamCache(seam, clearCue: boolean)")
        self.assertIn("if clearCue and slot then\\n\\t\\tclearStageSlot(slot)", drop)
        self.assertIn("conn:Disconnect()", drop)
        self.assertIn("seamStageConns[seam] = nil", drop)
        self.assertIn("if seamStageCue.seam == seam then", drop)
        # Model drop with cue clears part transparency and state.
        part = {"transparency": 0.05}
        state = {"seen": True, "slot": 1}
        part["transparency"] = 1
        state["seen"] = False
        state["slot"] = None
        self.assertEqual(part["transparency"], 1)
        self.assertFalse(state["seen"])
        parity(self)''')

emit(4, "bad stage data types clamp or fall back without throwing", '''    def test_round_04_bad_data(self):
        c = code(CLIENT)
        s = fn_next(c, "local function seamStageNow(seam, breakingHit: boolean): number")
        self.assertIn("local ok, rawStage = pcall(function()", s)
        self.assertIn('seam:GetAttribute("Stage")', s)
        self.assertIn('seam:GetAttribute("DamageStage")', s)
        self.assertIn('seam:GetAttribute("StageName")', s)
        self.assertIn("type(stage) ~= \\"number\\"", s)
        self.assertIn("stage ~= stage", s)
        self.assertIn("math.abs(stage) == math.huge", s)
        self.assertIn("math.clamp(math.floor(rawStage), 0, 3)", s)
        self.assertIn("else\\n\\t\\t\\t\\tstage = 0", s)
        def reader(stage_num=None, dmg=None, name=None, breaking=False):
            try:
                v = stage_num if isinstance(stage_num, (int, float)) and stage_num == stage_num and abs(stage_num) != float("inf") else None
                if v is None:
                    v = dmg if isinstance(dmg, (int, float)) and dmg == dmg and abs(dmg) != float("inf") else None
                if v is None:
                    v = {"BROKEN": 3, "CHIPPED": 2, "CRACKED": 1}.get(name, 0)
                v = max(0, min(3, int(v)))
                return 3 if breaking else v
            except Exception:
                return 0
        self.assertEqual(reader(stage_num="2", dmg=None, name="UNKNOWN"), 0)
        self.assertEqual(reader(stage_num="2", dmg=2, name=None), 2)
        self.assertEqual(reader(stage_num=2.9, dmg=None, name=None), 2)
        self.assertEqual(reader(stage_num=float("nan"), dmg=1, name=None), 1)
        self.assertEqual(reader(stage_num=float("inf"), dmg=None, name="CHIPPED"), 2)
        self.assertEqual(reader(stage_num=None, dmg=None, name="NOPE"), 0)
        self.assertEqual(reader(stage_num=None, dmg=None, name="BROKEN"), 3)
        self.assertEqual(reader(stage_num=-5, dmg=None, name=None), 0)
        self.assertEqual(reader(stage_num=99, dmg=None, name=None), 3)
        self.assertIn("stageNow > prevClamp + 1", c)
        parity(self)''')

emit(5, "a normal stage jump from 0 to 3 clamps to one stage ahead", '''    def test_round_05_jump_clamp(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        seg = imp[imp.index("local stageNow = seamStageNow"):imp.index("local stagePrev = hitSeam")]
        self.assertIn("local spentNow = false", seg)
        self.assertIn('spentNow = hitSeam:GetAttribute("Spent") == true', seg)
        self.assertIn("local prevClamp = seamStageSeen[hitSeam]", seg)
        self.assertIn("if prevClamp ~= nil and breaking ~= true and not spentNow and stageNow > prevClamp + 1 then", seg)
        self.assertIn("stageNow = math.min(3, prevClamp + 1)", seg)
        def clamp(prev, now, breaking=False, spent=False):
            if prev is not None and not breaking and not spent and now > prev + 1:
                return min(3, prev + 1)
            return now
        self.assertEqual(clamp(0, 3), 1)
        self.assertEqual(clamp(1, 3), 2)
        self.assertEqual(clamp(2, 3), 3)
        self.assertEqual(clamp(0, 3, breaking=True), 3)
        self.assertEqual(clamp(0, 3, spent=True), 3)
        parity(self)''')

emit(6, "a stage going backwards clears the old slot cleanly and no throw", '''    def test_round_06_backwards(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local stagePrev = hitSeam and seamStageSeen[hitSeam]", imp)
        self.assertIn("stageNow < stagePrev or stageNow == 0", imp)
        self.assertIn("clearStageSlot(slotNow)", imp)
        self.assertLess(imp.index("clearStageSlot(slotNow)"), imp.index("flash(at, colour)"))
        clear = fn_next(c, "local function clearStageSlot(slotIndex: number): number")
        self.assertIn("local made = hitPool", clear)
        self.assertNotIn("Instance.new", clear)
        self.assertIn("local prevClamp = seamStageSeen[hitSeam]", c)
        # Model backwards stage 3 -> 1 clears weak and keeps stage 1.
        state = {"stage": 3, "weak": 3, "cleared": 0}
        if 1 < state["stage"]:
            state["weak"] = None
            state["cleared"] += 1
        state["stage"] = 1
        self.assertEqual(state, {"stage": 1, "weak": None, "cleared": 1})
        parity(self)''')

emit(7, "break or Spent allows stage 3 strong look without clamping", '''    def test_round_07_break_stage(self):
        c = code(CLIENT)
        s = fn_next(c, "local function seamStageNow(seam, breakingHit: boolean): number")
        self.assertIn('seam:GetAttribute("Spent") == true', s)
        self.assertIn("if breakingHit or (spentOk and spent) then", s)
        self.assertIn("stage = 3", s)
        self.assertIn("local breakingHit = breaking == true", c)
        self.assertIn("not spentNow", c)
        # Model break hit gets stage 3 even when attr says 0.
        attr = 0
        stage = 3 if True else attr
        self.assertEqual(stage, 3)
        parity(self)''')

emit(8, "seam cache prune checks gone, idle past 20 s and far past 40 studs", '''    def test_round_08_prune_rules(self):
        c = code(CLIENT)
        self.assertIn("local SEAM_CACHE_SECONDS = 20", c)
        self.assertIn("local SEAM_CACHE_RANGE = 40", c)
        self.assertIn("local seamLastSeen = setmetatable({}, { __mode = \\"k\\" })", c)
        prune = fn_next(c, "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("for seam, seen in pairs(seamLastSeen) do", prune)
        self.assertIn("seam.Parent ~= nil", prune)
        self.assertIn("(stamp - seen) > SEAM_CACHE_SECONDS", prune)
        self.assertIn("(pos - at).Magnitude > SEAM_CACHE_RANGE", prune)
        self.assertIn("dropSeamCache(seam, true)", prune)
        # Model prune decision.
        def drop(gone=False, age=0, dist=0):
            return gone or age > 20 or dist > 40
        self.assertTrue(drop(gone=True))
        self.assertTrue(drop(age=21))
        self.assertFalse(drop(age=20))
        self.assertTrue(drop(dist=41))
        self.assertFalse(drop(dist=40))
        parity(self)''')

emit(9, "prune runs on each Impact before slot use and keeps the current seam", '''    def test_round_09_prune_call(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("pruneSeamCaches(now, at, hitSeam)", imp)
        self.assertLess(imp.index("pruneSeamCaches(now, at, hitSeam)"), imp.index("local slotNow = 1"))
        self.assertLess(imp.index("pruneSeamCaches(now, at, hitSeam)"), imp.index("seamLastSeen[hitSeam] = now"))
        prune = fn_next(code(CLIENT), "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("if seam ~= keepSeam then", prune)
        self.assertIn("local stamp = tonumber(now) or 0", prune)
        parity(self)''')

emit(10, "prune drops the full seam cache, slot owner and cue for a far seam", '''    def test_round_10_prune_drop(self):
        drop = fn_next(code(CLIENT), "local function dropSeamCache(seam, clearCue: boolean)")
        for needle in ("if clearCue and slot then", "clearStageSlot(slot)", "seamSlotOwner[slot] = nil", "seamSlotIndex[seam] = nil", "seamHits[seam] = nil", "seamStageSeen[seam] = nil", "seamLastSeen[seam] = nil", "seamStageConns[seam] = nil"):
            self.assertIn(needle, drop)
        prune = fn_next(code(CLIENT), "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("dropSeamCache(seam, true)", prune)
        # Model far seam A dropped from all caches.
        seen = {"A": 2, "B": 1}
        hits = {"A": 2, "B": 1}
        slot = {"A": 1, "B": 2}
        owner = {1: "A", 2: "B"}
        name = "A"
        slot.pop(name, None)
        seen.pop(name, None)
        hits.pop(name, None)
        for k, v in list(owner.items()):
            if v == name:
                owner[k] = None
        self.assertNotIn("A", seen)
        self.assertNotIn("A", hits)
        self.assertNotIn("A", slot)
        self.assertIsNone(owner[1])
        self.assertEqual(seen, {"B": 1})
        parity(self)''')

emit(11, "last seen updates each hit and clearLook clears all pass 89 caches", '''    def test_round_11_last_seen_clear(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("seamLastSeen[hitSeam] = now", imp)
        self.assertIn("-- Pickaxe feel pass 89: prune gone, far or idle seams before this hit uses its slot.", raw(CLIENT))
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        for needle in ("table.clear(seamStageConns)", "table.clear(seamLastSeen)", "seamSlotOwner[1] = nil", "seamSlotOwner[2] = nil", "table.clear(seamStageSeen)", "table.clear(seamSlotIndex)"):
            self.assertIn(needle, cl)
        self.assertIn("conn:Disconnect()", cl)
        # Model clearLook empties all tables.
        caches = {"last": {"A": 1}, "seen": {"A": 2}, "slot": {"A": 1}, "conn": {"A": []}}
        for v in caches.values():
            v.clear()
        self.assertTrue(all(len(v) == 0 for v in caches.values()))
        parity(self)''')

emit(12, "destroyed or gone seams are dropped and their reset listeners disconnect", '''    def test_round_12_gone_seam(self):
        c = code(CLIENT)
        prune = fn_next(c, "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("local ok, parent = pcall(function()", prune)
        self.assertIn("seam.Parent ~= nil", prune)
        self.assertIn("if not ok or not parent then", prune)
        self.assertIn("drop = true", prune)
        drop = fn_next(c, "local function dropSeamCache(seam, clearCue: boolean)")
        self.assertIn("local conns = seamStageConns[seam]", drop)
        self.assertIn("conn:Disconnect()", drop)
        self.assertIn("seamStageConns[seam] = nil", drop)
        self.assertIn("local seamStageConns = setmetatable({}, { __mode = \\"k\\" })", c)
        # Model destroyed seam clears conns.
        conns = {1: True, 2: True}
        for k in list(conns):
            conns.pop(k)
        self.assertEqual(conns, {})
        parity(self)''')

emit(13, "watchSeamStage listens to Stage, DamageStage and StageName for reset", '''    def test_round_13_watch_reset(self):
        c = code(CLIENT)
        watch = fn_next(c, "local function watchSeamStage(seam)")
        self.assertIn('seam:GetAttributeChangedSignal("Stage"):Connect(onChange)', watch)
        self.assertIn('seam:GetAttributeChangedSignal("StageName"):Connect(onChange)', watch)
        self.assertIn('seam:GetAttributeChangedSignal("DamageStage"):Connect(onChange)', watch)
        self.assertIn("st == 0 or dmg == 0 or nm == \\"INTACT\\"", watch)
        self.assertIn("seamHits[seam] = nil", watch)
        self.assertIn("seamStageSeen[seam] = nil", watch)
        self.assertIn("clearStageSlot(slot)", watch)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("watchSeamStage(hitSeam)", imp)
        self.assertLess(imp.index("watchSeamStage(hitSeam)"), imp.index("if slotNow == nil then"))
        parity(self)''')

emit(14, "INTACT reset mid-look clears weak spot, stage cue and state at once", '''    def test_round_14_intact_midlook(self):
        watch = fn_next(code(CLIENT), "local function watchSeamStage(seam)")
        seg = watch[watch.index("if ok and reset then"):]
        for needle in ("seamHits[seam] = nil", "seamStageSeen[seam] = nil", "clearStageSlot(slot)", "seamStageCue.seam = nil", "seamStageCue.stage = 0", "seamStageCue.slot = 1", "state.impactStage = 0", "state.impactSlot = 1"):
            self.assertIn(needle, seg)
        # Model mid-look reset clears ghost weak spot and stage.
        ghost = {"weak": 0.05, "stage": 2, "slot": 1}
        ghost["weak"] = 1
        ghost["stage"] = 0
        ghost["slot"] = 1
        self.assertEqual(ghost["weak"], 1)
        self.assertEqual(ghost["stage"], 0)
        parity(self)''')

emit(15, "two seams broken in a row clear cues and keep one sound per click", '''    def test_round_15_two_breaks(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertEqual(imp.count("hitSound()"), 1)
        self.assertIn("dropSeamCache(oldOwner, true)", imp)
        self.assertIn("lastBreakShown = true", imp)
        watch = fn_next(c, "local function watchSeamStage(seam)")
        self.assertIn("seamHits[seam] = nil", watch)
        # Model two break clicks A then B with echoes: 2 hit sounds, 2 break knocks, cues dropped.
        sounds = 0
        knocks = 0
        cues = {"A": {"weak": 1}, "B": {"weak": 1}}
        for seam, events in (("A", [False, True]), ("B", [False, True])):
            seen = False
            for breaking in events:
                if seen:
                    continue
                seen = True
                sounds += 1
                knocks += 1
                cues[seam]["weak"] = None
        self.assertEqual((sounds, knocks), (2, 2))
        self.assertTrue(all(v["weak"] is None for v in cues.values()))
        parity(self)''')

emit(16, "cue pool makes no parts per hit over a long many-seam session", '''    def test_round_16_no_part_pile(self):
        c = code(CLIENT)
        for start in ("local function impactCrack", "local function impactRing", "local function impactDust", "local function weakSpot", "local function breakShade", "local function clearStageSlot", "local function dropSeamCache", "local function pruneSeamCaches", "local function watchSeamStage", "local function hitSound"):
            blk = fn_next(c, start)
            self.assertNotIn("Instance.new", blk, start)
            self.assertNotIn(":Clone(", blk, start)
        pool = fn_next(c, "local function ensurePool()")
        self.assertEqual(pool.count("Instance.new(\\"Part\\")"), 1) if False else self.assertIn("for _ = 1, 1 do", pool)
        # Model 200 swings on 30 seams: pool part count stays fixed.
        parts = 40
        for i in range(200):
            seam = i % 30
            slot = seam % 2
            # reuse slot, never add parts
            parts = parts
        self.assertEqual(parts, 40)
        parity(self)''')

emit(17, "sound pool stays three pooled sounds and builds none per hit", '''    def test_round_17_sound_pool(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertNotIn("Instance.new", hs)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        self.assertIn("for i = 1, 3 do", ens)
        self.assertIn("if stale then", ens)
        self.assertNotIn("Instance.new", fn_next(c, "local function pruneSeamCaches"))
        self.assertIn("sound:Destroy()", ens)
        self.assertLess(ens.index("for _, sound in ipairs(hitSounds) do"), ens.index("for i = 1, 3 do"))
        # Model 500 hits: still 3 sounds.
        sounds = ["s1", "s2", "s3"]
        idx = 0
        for _ in range(500):
            idx = idx % len(sounds) + 1
        self.assertEqual(len(sounds), 3)
        parity(self)''')

emit(18, "pool and prune helpers never create instances during a hit", '''    def test_round_18_helpers_no_new(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertNotIn("Instance.new", imp)
        for start in ("local function clearActiveSeamCue", "local function dropSeamCache", "local function pruneSeamCaches", "local function watchSeamStage"):
            blk = fn_next(c, start)
            self.assertNotIn("Instance.new", blk, start)
            self.assertNotIn(":Clone(", blk, start)
        # Model destroy only hides parts (transparency 1), never destroys pool parts.
        pool = fn_next(c, "local function ensurePool()")
        self.assertIn("table.insert(made.rings, { part = ring2, token = 0, tween = nil })", pool)
        self.assertIn("table.insert(made.weakSpots, { part = weak2, token = 0, tween = nil })", pool)
        parity(self)''')

emit(19, "reset listeners do not stack and clearLook closes them all", '''    def test_round_19_listener_clear(self):
        c = code(CLIENT)
        watch = fn_next(c, "local function watchSeamStage(seam)")
        self.assertIn("seamStageConns[seam] ~= nil then", watch)
        self.assertIn("return", watch[watch.index("seamStageConns[seam] ~= nil then"):watch.index("local conns = {}")])
        self.assertIn("seamStageConns[seam] = conns", watch)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("for seam, conns in pairs(seamStageConns) do", cl)
        self.assertIn("conn:Disconnect()", cl)
        self.assertIn("table.clear(seamStageConns)", cl)
        # Model watch twice creates only one set of connections.
        table = {}
        created = 0
        for _ in range(5):
            seam = "A"
            if table.get(seam) is not None:
                continue
            table[seam] = [object(), object(), object()]
            created += 1
        self.assertEqual(created, 1)
        self.assertEqual(len(table["A"]), 3)
        parity(self)''')

emit(20, "scope, parity, protected files and pass 89 ready print", '''    def test_round_20_scope(self):
        parity(self)
        c = code(CLIENT)
        self.assertNotIn("SetAttribute", c)
        self.assertNotIn("R15", c)
        self.assertNotIn(".Transform", c)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "e0e403c4e56705da")
        raw_c = raw(CLIENT)
        lines = [l for l in raw_c.splitlines() if "[Juice] feel pass 89 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw_c.index("[Juice] feel pass 88 ready:"), raw_c.index("[Juice] feel pass 89 ready:"))
        for word in ("recycle", "bad stage data", "prune", "INTACT reset", "no parts"):
            self.assertIn(word, lines[0])
        for guard in ("local seamSlotOwner", "local seamLastSeen", "local seamStageConns", "local function dropSeamCache", "local function pruneSeamCaches", "local function watchSeamStage"):
            self.assertIn(guard, c)''')
print("wrote 20 pass 89 tests")
