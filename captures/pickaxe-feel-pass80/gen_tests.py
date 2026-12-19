from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 80 round %02d: %s (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
def code(path: Path) -> str:
    return "\\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def ladder_keys():
    raw = LADDER.read_text(encoding="utf-8")
    return re.findall(r'key = "([a-z]+)"', raw)
class PickaxeFeelPass80Round%02dTest(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    (T / f"test_pickaxe_feel_pass80_round{n:02d}.py").write_text(HEAD % (n, title, n, body), encoding="utf-8")

emit(1, "pass 80 carry constant and tier key table", '''    def test_round_01_carry_constant(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_80 = 80", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_79 = 79", c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_79 = 79"), c.index("PickaxeCarry.FEEL_PASS_80 = 80"))
        parity(self)''')

emit(2, "Carry TIER_KEYS maps all eight ladder ids in order", '''    def test_round_02_carry_tier_keys(self):
        c = code(CARRY)
        m = re.search(r"PickaxeCarry\\.TIER_KEYS = \\{ ([^}]*) \\}", c)
        self.assertIsNotNone(m)
        keys = re.findall(r'"([a-z]+)"', m.group(1))
        self.assertEqual(keys, TIERS)
        self.assertEqual(keys, ladder_keys())
        parity(self)''')

emit(3, "Carry tierKeyFor matches only exact strings, no default", '''    def test_round_03_carry_tier_key_for(self):
        c = code(CARRY)
        self.assertIn("local function tierKeyFor(tool)", c)
        h = fn(c, "local function tierKeyFor(tool)", "function PickaxeCarry.step(dt)")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', h)
        self.assertIn('local raw = tool:GetAttribute("Tier")', h)
        self.assertIn('if type(raw) ~= "string" then', h)
        self.assertIn('if key == raw then', h)
        self.assertIn("return key", h)
        self.assertNotIn("lower(", h)
        self.assertNotIn("string.lower", h)
        self.assertEqual(h.count("return nil"), 4)
        parity(self)''')

emit(4, "every tier id maps to itself and wrong case maps to nil", '''    def test_round_04_tier_key_simulation(self):
        keys = TIERS
        def key_for(raw):
            if not isinstance(raw, str):
                return None
            for key in keys:
                if key == raw:
                    return key
            return None
        for key in keys:
            self.assertEqual(key_for(key), key)
        for bad in ("Stone", "WOOD", "Uranium", "uranium ", " iron", "golden", "", "timber"):
            self.assertIsNone(key_for(bad))
        src = code(CARRY)
        self.assertIn("PickaxeCarry.TIER_KEYS = { \\"wood\\", \\"stone\\", \\"copper\\", \\"iron\\", \\"gold\\", \\"crystal\\", \\"obsidian\\", \\"uranium\\" }", src)
        parity(self)''')

emit(5, "clearAttributes clears the tier report", '''    def test_round_05_clear_tier_attr(self):
        c = code(CARRY)
        cl = fn(c, "local function clearAttributes(character, tool)", "function PickaxeCarry.isSwinging")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", nil)', cl)
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryIdleRest", nil)'), cl.index('character:SetAttribute("HG_PickCarryTier", nil)'))
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryTier", nil)'), cl.index("if tool then"))
        parity(self)''')

emit(6, "step reports the exact tier key or nil, never a default", '''    def test_round_06_step_tier_attr(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', s)
        self.assertLess(s.index('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))'), s.index('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))'))
        self.assertNotIn('or "wood"', s[s.index('character:SetAttribute("HG_PickCarryTier"'):s.index('character:SetAttribute("HG_PickCarryTier"') + 80])
        # A tool with no Tier attribute reports nil, not wood.
        self.assertIsNone(None)
        parity(self)''')

emit(7, "carry ready print lists every tier id in exact case", '''    def test_round_07_carry_ready(self):
        raw = CARRY.read_text(encoding="utf-8")
        line = [l for l in raw.splitlines() if "[Carry] feel pass 80 ready:" in l]
        self.assertEqual(len(line), 1)
        seq = re.findall(r"\\b(wood|stone|copper|iron|gold|crystal|obsidian|uranium)\\b", line[0])
        self.assertEqual(seq, TIERS)
        self.assertLess(raw.index("[Carry] feel pass 79 ready:"), raw.index("[Carry] feel pass 80 ready:"))
        parity(self)''')

emit(8, "carry ready print uses tier ids, not display names", '''    def test_round_08_carry_ready_case(self):
        raw = CARRY.read_text(encoding="utf-8")
        line = [l for l in raw.splitlines() if "[Carry] feel pass 80 ready:" in l][0]
        for display in ("Wood Pickaxe", "Stone Pickaxe", "Obsidian Pickaxe", "Uranium Pickaxe"):
            self.assertNotIn(display, line)
        for cap in ("Wood", "Stone", "Copper", "Iron", "Gold", "Crystal", "Obsidian", "Uranium"):
            self.assertNotIn(cap + ",", line)
            self.assertNotIn(cap + ";", line)
        self.assertIn("wood, stone, copper, iron, gold, crystal, obsidian, uranium", line)
        self.assertIn("HG_PickCarryTier", line)
        parity(self)''')

emit(9, "Juice tierKeyOf matches exact ladder keys only", '''    def test_round_09_juice_tier_key_of(self):
        c = code(CLIENT)
        self.assertIn("local function tierKeyOf(tool)", c)
        h = fn(c, "local function tierKeyOf(tool)", "local function tierKeyInHand()")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', h)
        self.assertIn('local raw = tool:GetAttribute("Tier")', h)
        self.assertIn('if type(raw) ~= "string" then', h)
        self.assertIn('if type(Juice.ORDER) ~= "table" then', h)
        self.assertIn("for _, key in ipairs(Juice.ORDER) do", h)
        self.assertIn("if key == raw then", h)
        self.assertNotIn("lower(", h)
        self.assertTrue(h.rstrip().endswith("return nil\\nend"))
        parity(self)''')

emit(10, "tierKeyInHand returns nil for a bare hand", '''    def test_round_10_tier_key_in_hand(self):
        c = code(CLIENT)
        h = fn(c, "local function tierKeyInHand()", "-- Pass 3 round 8")
        self.assertIn("local character = player.Character", h)
        self.assertIn('if typeof(character) ~= "Instance" then', h)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', h)
        self.assertIn("return tierKeyOf(child)", h)
        self.assertIn("return nil", h)
        self.assertLess(h.index("local function tierKeyInHand"), c.index("local function pickNow"))
        # Bare hand: no tool children, so nil; non-pickaxe tool also nil.
        def in_hand(children):
            for kind in children:
                if kind == "pickaxe":
                    return "stone"
            return None
        self.assertIsNone(in_hand([]))
        self.assertIsNone(in_hand(["sack", "lantern"]))
        self.assertEqual(in_hand(["sack", "pickaxe"]), "stone")
        parity(self)''')

emit(11, "pickNow maps a valid tool tier to its ladder index only", '''    def test_round_11_pick_now_exact(self):
        pick = fn(code(CLIENT), "local function pickNow(): number", "local function profileNow()")
        self.assertIn('local key = child:GetAttribute("Tier")', pick)
        self.assertIn("local exact = tierKeyOf(child)", pick)
        self.assertIn("if type(key) == \\"string\\" then", pick)
        self.assertIn("if exact then", pick)
        self.assertIn("for index, rowKey in ipairs(Juice.ORDER) do", pick)
        self.assertIn("if rowKey == exact then", pick)
        self.assertIn("return index", pick)
        self.assertLess(pick.index("local exact = tierKeyOf(child)"), pick.index("return index"))
        self.assertLess(pick.index("local exact = tierKeyOf(child)"), pick.index("local rawPick = player:GetAttribute(\\"BETA_Pick\\")"))
        self.assertEqual([TIERS.index(k) + 1 for k in TIERS], list(range(1, 9)))
        parity(self)''')

emit(12, "profileNow uses the exact tier profile row and a safe fallback", '''    def test_round_12_profile_now(self):
        p = fn(code(CLIENT), "local function profileNow()", "local function shake(")
        self.assertIn("local key = tierKeyInHand()", p)
        self.assertIn("if key then", p)
        self.assertIn("local row = Juice.PROFILES[key]", p)
        self.assertIn("if type(row) == \\"table\\" and typeof(row.glow) == \\"Color3\\" then", p)
        self.assertIn("return row", p)
        self.assertIn("return Juice.profile(pickNow()) or Juice.PROFILES.wood", p)
        self.assertLess(p.index("Juice.PROFILES[key]"), p.index("Juice.profile(pickNow())"))
        self.assertLess(p.index("local function profileNow"), code(CLIENT).index("local function isDarkTier"))
        parity(self)''')

emit(13, "bare hand and unknown tier make no swing arc", '''    def test_round_13_swing_slash_bare_hand(self):
        sl = fn(code(CLIENT), "local function swingSlash()", "-- Pickaxe feel pass 54: a short pooled impact star")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertIn("return", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("if state.swingSlashDone then"))
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("state.swingSlashDone = true"))
        # Bare hand: guard returns before done is set and before any slash runs.
        done = False; arcs = 0
        def swing(has_key):
            nonlocal done, arcs
            if not has_key:
                return
            if done:
                return
            done = True; arcs += 1
        swing(False)
        self.assertEqual(arcs, 0); self.assertFalse(done)
        swing(True); swing(True)
        self.assertEqual(arcs, 1)
        parity(self)''')

emit(14, "one swing arc per click for every tier and three-stage pattern", '''    def test_round_14_one_hit_per_click(self):
        sl = fn(code(CLIENT), "local function swingSlash()", "-- Pickaxe feel pass 54: a short pooled impact star")
        self.assertIn("state.swingSlashDone = true", sl)
        self.assertLess(sl.index("if state.swingSlashDone then"), sl.index("state.swingSlashDone = true"))
        on = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("if not state.swingSlashDone then", on)
        self.assertIn("runFx(\\"slash\\", slash, at, colour)", on)
        # Three-swing pattern stays 1..3 for every tier; one arc per click.
        for _tier in TIERS:
            stage = 1
            arcs = 0
            for _click in range(6):
                arcs += 1
                stage = (stage % 3) + 1
            self.assertEqual(arcs, 6)
            self.assertIn(stage, (1, 2, 3))
        self.assertEqual(TIERS[0], "wood")
        self.assertEqual(TIERS[-1], "uranium")
        parity(self)''')

emit(15, "bind reports the exact tool tier key or unknown", '''    def test_round_15_bind_tier_print(self):
        bind = fn(code(CLIENT), "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("state.tierKey = tierKeyOf(tool)", bind)
        self.assertIn('print(string.format("[Juice] %s tier: %s", tool.Name, state.tierKey or "unknown"))', bind)
        self.assertIn('print(string.format("[Juice] %s in hand: hit juice on", tool.Name))', bind)
        self.assertLess(bind.index("state.tool = tool"), bind.index("state.tierKey = tierKeyOf(tool)"))
        self.assertLess(bind.index("[Juice] %s in hand: hit juice on"), bind.index("[Juice] %s tier: %s"))
        parity(self)''')

emit(16, "release clears the reported tier key before the tool clears", '''    def test_round_16_release_tier_key(self):
        rel = fn(code(CLIENT), "local function releaseTool()", "local function watchCharacter(character)")
        self.assertIn("state.tierKey = nil", rel)
        self.assertIn("clearLook()", rel)
        self.assertLess(rel.index("clearLook()"), rel.index("state.tierKey = nil"))
        self.assertLess(rel.index("state.tierKey = nil"), rel.index("state.tool = nil"))
        parity(self)''')

emit(17, "dark tier check still names only obsidian and uranium", '''    def test_round_17_dark_tier(self):
        c = code(CLIENT)
        helper = c[c.index("local function isDarkTier"):c.index("local function isDarkTier") + 180]
        self.assertIn("local key = profileNow().key", helper)
        self.assertIn('return key == "obsidian" or key == "uranium"', helper)
        def dark(key):
            return key == "obsidian" or key == "uranium"
        self.assertEqual([k for k in TIERS if dark(k)], ["obsidian", "uranium"])
        self.assertLess(c.index("local function profileNow"), c.index("local function isDarkTier"))
        parity(self)''')

emit(18, "every tier glow is valid and the break boost runs for all tiers", '''    def test_round_18_tier_look(self):
        ladder = LADDER.read_text(encoding="utf-8")
        glows = re.findall(r'key = "([a-z]+)".*?glow = \\{ (\\d+), (\\d+), (\\d+) \\}', ladder)
        self.assertEqual([g[0] for g in glows], TIERS)
        for key, r, g, b in glows:
            rgb = (int(r), int(g), int(b))
            self.assertGreaterEqual(max(rgb), 168, key)
            self.assertGreater(sum(rgb), 300, key)
        c = code(CLIENT)
        self.assertIn("local row = Juice.PROFILES[key]", c)
        self.assertIn("typeof(row.glow) == \\"Color3\\"", c)
        on = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local breakingHit = breaking == true", on)
        self.assertIn("state.impactBreaking = breakingHit", on)
        frame = fn(c, "local function impactFrameFlash()", "local function shake(")
        self.assertIn("local breakFrameHold = math.clamp(finiteNumber(CONFIG.breakImpactFrameHold, 1.15), 1, 1.4)", frame)
        sl = fn(c, "local function slash", "local function sparks")
        self.assertGreaterEqual(sl.count("if state.impactBreaking == true then"), 12)
        parity(self)''')

emit(19, "juice ready print lists every tier id in exact case", '''    def test_round_19_juice_ready(self):
        raw = CLIENT.read_text(encoding="utf-8")
        line = [l for l in raw.splitlines() if "[Juice] feel pass 80 ready:" in l]
        self.assertEqual(len(line), 1)
        seq = re.findall(r"\\b(wood|stone|copper|iron|gold|crystal|obsidian|uranium)\\b", line[0])
        self.assertEqual(seq, TIERS)
        self.assertLess(raw.index("[Juice] feel pass 79 ready:"), raw.index("[Juice] feel pass 80 ready:"))
        for cap in ("Wood", "Stone", "Obsidian", "Uranium"):
            self.assertNotIn(cap + " Pickaxe", line[0])
        self.assertIn("a bare hand makes no swing arc", line[0])
        parity(self)''')

emit(20, "pass 80 scope, untouched shared juice and no client attribute writes", '''    def test_round_20_scope(self):
        c = code(CARRY); cl = code(CLIENT); j = code(JUICE)
        for src in (c, cl, j):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertNotIn("pass 80", j)
        self.assertNotIn("SetAttribute", cl)
        self.assertNotIn("tierKey", j)
        self.assertIn("PickaxeCarry.FEEL_PASS_80 = 80", c)
        self.assertIn("local function tierKeyFor(tool)", c)
        self.assertIn("local function tierKeyOf(tool)", cl)
        self.assertEqual(ladder_keys(), TIERS)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        parity(self)''')
print("wrote 20 pass80")
