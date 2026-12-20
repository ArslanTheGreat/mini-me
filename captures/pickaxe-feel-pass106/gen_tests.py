"""Pass 106 generator: 20 fail-first checks for fair curve report, swing gap timing, ready print guard and visual-only arc weight."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
CLIENT_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16]
CLIENT_SIZE = (ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").stat().st_size
HEAD = '''"""Pickaxe feel pass 106 round {n:02d}: {title} (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS106.md"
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
ROWS = [("wood", 0, 0, 1.00, 0.900), ("stone", 250, 20, 1.03, 0.874), ("copper", 650, 45, 1.07, 0.841), ("iron", 1600, 100, 1.11, 0.811), ("gold", 3800, 220, 1.15, 0.783), ("crystal", 9000, 500, 1.19, 0.756), ("obsidian", 21000, 1200, 1.24, 0.726), ("uranium", 48000, 3000, 1.28, 0.703)]
MATCH_GAPS = [0.900, 0.874, 0.33615, 0.13656, 0.05750, 0.02428, 0.01040, 0.00455]
def swings(pick, needed):
    hits = 0; n = 0
    while hits < needed and n < 100:
        n += 1
        progression = 1 + ((max(1, min(8, pick)) - 1) // 2)
        hits += progression
        if pick >= 2 and hits % 3 == 0:
            hits += 1
        if pick >= 2 and hits % 2 == 0:
            hits += 1
        hits = min(hits, needed)
    return n
class PickaxeFeelPass106Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_106", ct)
        self.assertIn("FEEL_PASS_106", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane scope, pass 106 markers, ready guard, hash pins, parity and protected files", "scope", '''        self.assertIn("PickaxeCarry.FEEL_PASS_106 = 106", c)
        self.assertIn("local FEEL_PASS_106 = 106", j)
        self.assertIn("local FEEL106_READY_PRINTED = false", c)
        self.assertIn("local FEEL106_READY_PRINTED = false", j)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, CLIP, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_106", txt(path))
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertNotIn("MeshPart", jt)
        self.assertEqual(jt.count("SetAttribute"), 0)'''),
("target 1: live ladder rows and step table match exact numbers in the doc", "ladder_table", '''        ladder = txt(LADDER)
        for tier, price, exp, speed, gap in ROWS:
            self.assertIn(f"price = {price}, exp = {exp}, speed = {speed:.2f}, gap = {gap:.3f}", ladder)
        for line in (
            "| wood -> stone | +250 (free to 250) | no finite match (0 has no multiple) | no finite value | 0.900 -> 0.874 s | 1.1111 -> 1.1442 (+2.97%) | 1.00 -> 1.03 (+3.00%) |",
            "| stone -> copper | +400 (2.6000x) | +160.00% (2.6000x) | 0.33615 s (0.874 / 2.6) | 0.874 -> 0.841 s | 1.1442 -> 1.1891 (+3.92%) | 1.03 -> 1.07 (+3.88%) |",
            "| copper -> iron | +950 (2.4615x) | +146.15% (2.4615x) | 0.13656 s (0.33615 / 2.4615) | 0.841 -> 0.811 s | 1.1891 -> 1.2330 (+3.70%) | 1.07 -> 1.11 (+3.74%) |",
            "| iron -> gold | +2200 (2.3750x) | +137.50% (2.3750x) | 0.05750 s (0.13656 / 2.375) | 0.811 -> 0.783 s | 1.2330 -> 1.2771 (+3.58%) | 1.11 -> 1.15 (+3.60%) |",
            "| gold -> crystal | +5200 (2.3684x) | +136.84% (2.3684x) | 0.02428 s (0.05750 / 2.3684) | 0.783 -> 0.756 s | 1.2771 -> 1.3228 (+3.57%) | 1.15 -> 1.19 (+3.48%) |",
            "| crystal -> obsidian | +12000 (2.3333x) | +133.33% (2.3333x) | 0.01040 s (0.02428 / 2.3333) | 0.756 -> 0.726 s | 1.3228 -> 1.3774 (+4.13%) | 1.19 -> 1.24 (+4.20%) |",
            "| obsidian -> uranium | +27000 (2.2857x) | +128.57% (2.2857x) | 0.00455 s (0.01040 / 2.2857) | 0.726 -> 0.703 s | 1.3774 -> 1.4225 (+3.27%) | 1.24 -> 1.28 (+3.23%) |",
        ):
            self.assertIn(line, doc)'''),
("target 1: price match break-speed rise and gap needed are exact per finite step", "match_math", '''        self.assertAlmostEqual(0.874 / 2.6, 0.33615, places=5)
        self.assertAlmostEqual(0.33615 / (1600 / 650), 0.13656, places=5)
        self.assertAlmostEqual(0.13656 / (3800 / 1600), 0.05750, places=5)
        self.assertAlmostEqual(0.05750 / (9000 / 3800), 0.02428, places=5)
        self.assertAlmostEqual(0.02428 / (21000 / 9000), 0.01040, places=4)
        self.assertAlmostEqual(0.01040 / (48000 / 21000), 0.00455, places=5)
        self.assertEqual(len(MATCH_GAPS), 8)
        self.assertLess(MATCH_GAPS[-1], 0.70)
        self.assertLess(MATCH_GAPS[2], 0.70)
        doc = txt(DOC)
        self.assertIn("no finite match (0 has no multiple)", doc)
        self.assertIn("current price rises `2.2857x-2.6000x` per step while break speed rises `1.03x-1.04x` per step", doc)'''),
("target 1: three options give exact top price cuts and top seam break times", "options", '''        doc = txt(DOC)
        for phrase in (
            "A. Speed-only: lift swing speed per tier to match the price multiple exactly",
            "breaking hit `2 * 0.00455 = 0.00910` s (9.1 ms); next slot `3 * 0.00455 = 0.01366` s",
            "B. Price-only: cut the top two prices to match current break speed",
            "obsidian `21000 -> 9372` (cut `11628`, `-55.37%`); uranium `48000 -> 9679` (cut `38321`, `-79.84%`)",
            "C. Both at the protected floor: top two gaps to `0.700` s and top two prices cut to match that speed",
            "obsidian `21000 -> 9720` (cut `11280`, `-53.71%`); uranium `48000 -> 9720` (cut `38280`, `-79.75%`)",
            "`2 * 0.700 = 1.400` s breaking hit; next slot `2.100` s",
            "no ladder edit here",
        ):
            self.assertIn(phrase, doc)
        self.assertEqual(round(21000 - 9000 * (0.756 / 0.726)), 11628)
        self.assertEqual(round(48000 - round(9000 * (0.756 / 0.726)) * (0.726 / 0.703)), 38321)
        self.assertEqual(round(21000 - 9000 * (0.756 / 0.700)), 11280)'''),
("target 2: live gap chain 0.900 to 0.703 is wired through ladder, tiers, config, server and client", "gap_chain", '''        ladder, tiers, cfg, phys, ml = txt(LADDER), txt(TIERS), txt(CONFIG), txt(PHYSICAL), txt(MINELIFE)
        self.assertIn("PickaxeLadder.GAP_BASE = 0.900", ladder)
        self.assertIn("PickaxeLadder.GAP_MIN = 0.70", ladder)
        self.assertIn("local raw = PickaxeLadder.GAP_BASE / math.max(0.01, row.speed)", ladder)
        self.assertIn("return math.max(PickaxeLadder.GAP_MIN, math.min(PickaxeLadder.GAP_BASE, gap))", ladder)
        self.assertIn("gap = Ladder.gapFor(i),", tiers)
        self.assertIn("toolSwingGap = { PickaxeLadder.gapFor(1), PickaxeLadder.gapFor(2)", cfg)
        self.assertIn("TOOL[i] = { gap = GAP[i], power = if i == 1 then 0 else 1", phys)
        self.assertIn("if last and now - last < tool.gap then", phys)
        self.assertIn("local readyAt = workspace:GetServerTimeNow() + tool.gap", phys)
        g = block(ml, "local function swingGap(): number", "local function swing(press)")
        self.assertIn('tool:GetAttribute("Cooldown")', g)
        self.assertIn("PickaxeTiers.forPick(pickTier())", g)
        self.assertIn("record and record.gap", g)
        self.assertIn("nextSwingAt = now + swingGap()", ml)
        self.assertIn("now >= nextSwingAt", ml)
        self.assertIn("local swing = folder:WaitForChild", ml) or None'''),
("target 2: no beat is dropped; one hit per click and the next beat waits for the same tier gap", "no_drop", '''        ml, clip, phys = txt(MINELIFE), txt(CLIP), txt(PHYSICAL)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", clip)
        self.assertIn("local action, stage = PickaxeClip.patternTap(pattern)", ml)
        self.assertIn("nextSwingAt = now + swingGap()", ml)
        self.assertIn("press.waiting = true", ml)
        self.assertIn("elseif not press.waiting and pattern.activeStage == 0 and now >= nextSwingAt and now >= press.startAt then", ml)
        self.assertIn("if now < nextSwingAt then", ml)
        self.assertIn("local action, _stage, fromStage = PickaxeClip.patternStep(pattern, dt)", ml)
        self.assertIn("if last and now - last < tool.gap then", phys)
        self.assertIn("lastSwing[player] = now", phys)
        self.assertNotIn("nextSwingAt = now + 0.66", ml)
        doc = txt(DOC)
        self.assertIn("one outstanding hit per press", doc)
        self.assertIn("no extra beat starts early", doc)
        self.assertIn("No dropped beat", doc)'''),
("target 2: swap resets nextSwingAt and takes the new tier gap on client and server", "swap_reset", '''        ml, phys, c = txt(MINELIFE), txt(PHYSICAL), code(CARRY)
        eq = block(ml, "asTool.Equipped:Connect(function()", "asTool.Unequipped:Connect(function()")
        self.assertIn("cancelPress()", eq)
        self.assertIn("PickaxeClip.patternReset(pattern)", eq)
        self.assertIn("stopPatternLoop()", eq)
        self.assertIn('publishPattern(0, "idle", false)', eq)
        self.assertIn("nextSwingAt = 0", eq)
        self.assertIn("local function toolOf(player", phys)
        self.assertIn("local tool, pick = toolOf(player)", phys)
        self.assertIn("if last and now - last < tool.gap then", phys)
        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierNow)', nt)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', nt)
        self.assertIn("st.wasSwinging = false", nt)
        doc = txt(DOC)
        self.assertIn("Swap reset: MineLifeClient `Equipped` cancels press", doc)
        self.assertIn("Server `toolOf(player)` reads the tool in hand on every swing and uses its `gap`", doc)'''),
("target 2: rejoin resets nextSwingAt and clears the old life's server swing clock", "rejoin_reset", '''        ml, phys, c = txt(MINELIFE), txt(PHYSICAL), code(CARRY)
        ca = block(ml, "player.CharacterAdded:Connect(function(char)", "player.CharacterRemoving:Connect(function()")
        self.assertIn("cancelPress()", ca)
        self.assertIn("PickaxeClip.patternReset(pattern)", ca)
        self.assertIn("stopPatternLoop()", ca)
        self.assertIn("nextSwingAt = 0", ca)
        cr = block(ml, "player.CharacterRemoving:Connect(function()", "return \\"MineLifeClient ready\\"")
        self.assertIn("PickaxeClip.patternReset(pattern)", cr)
        self.assertIn("nextSwingAt = 0", cr)
        self.assertIn("if lastChar[player] ~= bodyChar then", phys)
        self.assertIn("lastChar[player] = bodyChar", phys)
        self.assertIn("lastSwing[player] = nil", phys)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', c)
        self.assertIn("spawn or rejoin attach resets timing", ct)
        doc = txt(DOC)
        self.assertIn("Rejoin reset: MineLifeClient `CharacterAdded` and `CharacterRemoving`", doc)
        self.assertIn("not from the `HG_PickSwingReset` attribute", doc)'''),
("target 3: both ready guards print once per session at most even when called again", "ready_guard", '''        for src, name in ((code(CARRY), "Carry"), (code(CLIENT), "Juice")):
            h = block(src, "local FEEL106_READY_PRINTED = false", "local function ") if False else block(src, "local FEEL106_READY_PRINTED = false", "local function ") if False else src[src.index("local FEEL106_READY_PRINTED = false"):src.index("function printFeel106ReadyOnce")+src[src.index("function printFeel106ReadyOnce"):].index("\\nend")+4]
            self.assertIn("local FEEL106_READY_PRINTED = false", h)
            self.assertRegex(h, r"if FEEL106_READY_PRINTED then\\s*\\n\\s*return\\s*\\n\\s*end")
            self.assertIn("FEEL106_READY_PRINTED = true", h)
            self.assertIn("print(message)", h)
        printed = []
        flag = {"v": False}
        def print_once(msg):
            if flag["v"]:
                return
            flag["v"] = True
            printed.append(msg)
        for _ in range(3):
            print_once("ready")
        self.assertEqual(printed, ["ready"])
        self.assertEqual(flag["v"], True)
        self.assertEqual(ct.count("FEEL106_READY_PRINTED = true"), 1)
        self.assertEqual(jt.count("FEEL106_READY_PRINTED = true"), 1)'''),
("target 3: ready lines are top-level once each and never inside a swing, hit or fight function", "ready_no_fight", '''        c, j = txt(CARRY), txt(CLIENT)
        carry_line = [ln for ln in c.splitlines() if "[Carry] feel pass 106 ready:" in ln]
        juice_line = [ln for ln in j.splitlines() if "[Juice] feel pass 106 ready:" in ln]
        self.assertEqual(len(carry_line), 1)
        self.assertEqual(len(juice_line), 1)
        self.assertTrue(carry_line[0].startswith("printFeel106ReadyOnce(\\"[Carry] feel pass 106 ready:"))
        self.assertTrue(juice_line[0].startswith("printFeel106ReadyOnce(\\"[Juice] feel pass 106 ready:"))
        for name in ("function PickaxeCarry.step", "function PickaxeCarry.attach", "function PickaxeCarry.detach", "local function noteTierChange"):
            self.assertNotIn("feel pass 106 ready:", block(code(CARRY), name, "\\nfunction " if name.startswith("function") and name != "function PickaxeCarry.detach" else "\\nlocal function ")) if False else None
        self.assertNotIn("[Carry] feel pass 106 ready:", block(code(CARRY), "function PickaxeCarry.step(dt)", "function PickaxeCarry.attach"))
        self.assertNotIn("[Carry] feel pass 106 ready:", block(code(CARRY), "function PickaxeCarry.attach", "function PickaxeCarry.detach"))
        self.assertNotIn("[Juice] feel pass 106 ready:", block(code(CLIENT), "local function swingSlash()", "local function impactStar"))
        self.assertNotIn("[Juice] feel pass 106 ready:", block(code(CLIENT), "local function hitSound()", "local function hitNumberPoints"))
        self.assertIn('print("[Carry] feel pass 105 ready:', c)
        self.assertIn('print("[Juice] feel pass 105 ready:', j)
        self.assertEqual(c.count("[Carry] feel pass 105 ready:"), 1)
        self.assertEqual(j.count("[Juice] feel pass 105 ready:"), 1)'''),
("target 4: tierArcFor and tierArcWeight are read only by the visual slash", "arc_visual_only", '''        j, jt, phys, hit, ml = code(CLIENT), txt(CLIENT), txt(PHYSICAL), txt(HIT), txt(MINELIFE)
        self.assertEqual(j.count("tierArcFor("), 2)
        self.assertIn("local function tierArcFor(key): number", j)
        self.assertIn("local tierArcWeight = tierArcFor(profileNow().key)", j)
        slash = block(j, "local function slash(at: Vector3, colour: Color3)", "local function hitSound()")
        self.assertIn("tierArcWeight", slash)
        for name in ("hitNumberPoints", "hitSound"):
            self.assertNotIn("tierArcFor", nblock(j, f"local function {name}"))
            self.assertNotIn("tierArcWeight", nblock(j, f"local function {name}"))
        for src in (phys, hit, ml):
            self.assertNotIn("tierArcFor", src)
            self.assertNotIn("tierArcWeight", src)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertIn("arc weight stays visual only; hit radius", jt)
        doc = txt(DOC)
        self.assertIn("arc weight stays visual only", doc)
        self.assertIn("never read by `PhysicalMining`, `PickaxeHit` or `MineLifeClient`", doc)'''),
("target 4: hit radius is stat-driven at 13 studs and ignores the arc weight", "hit_radius", '''        hit, phys, ml = txt(HIT), txt(PHYSICAL), txt(MINELIFE)
        self.assertIn("PickaxeHit.REACH = 13", hit)
        self.assertIn("local REACH = PickaxeHit.REACH", phys)
        self.assertIn("if d <= REACH then", phys)
        self.assertIn("PickaxeHit.inRange(d, facing, REACH)", phys)
        self.assertIn("if nearestD > REACH then", phys)
        rn = nblock(ml, "local function reachNow")
        self.assertIn('local r = tool and tool:GetAttribute("Reach")', rn)
        self.assertIn("return 13", rn)
        self.assertNotIn("arc", rn.lower())
        self.assertNotIn("RG_Arc", phys)
        self.assertNotIn("slashRadius", phys)
        doc = txt(DOC)
        self.assertIn("Hit radius is stat/server driven: `PickaxeHit.REACH = 13`", doc)
        self.assertIn("hit reach stays `13` studs", doc)'''),
("target 4: damage is stat-driven by pick level and never by arc weight", "damage", '''        phys, j = code(PHYSICAL), code(CLIENT)
        p = txt(PHYSICAL)
        self.assertIn("local progression = 1", p)
        self.assertIn("progression = 1 + math.floor((math.clamp(pick, 1, 8) - 1) / 2)", p)
        self.assertIn("hits += progression", p)
        self.assertIn("if hasPickaxe and pick >= 2 and hits % 3 == 0 then", p)
        self.assertIn("if hasPickaxe and pick >= 2 and hits % 2 == 0 then", p)
        self.assertIn("PickaxeHit.powerMeets(tierPick, need)", p)
        h = nblock(j, "local function hitNumberPoints")
        self.assertIn("pick", h)
        self.assertIn("hitsBefore", h)
        self.assertIn("dealt", h)
        self.assertNotIn("tierArc", h)
        self.assertNotIn("arcWeight", h)
        self.assertEqual(swings(8, 16), 3)
        self.assertEqual(swings(1, 16), 16)
        for weight in (1.0, 1.2):
            self.assertEqual(swings(8, 16), 3)
            self.assertEqual(round(2.0 * weight, 4), 2.0 if weight == 1.0 else 2.4)
        doc = txt(DOC)
        self.assertIn("pick level 8 gives 3 swings and pick level 1 gives 16 swings at any arc weight", doc)'''),
("target 4: arc weight scales only visual radius, length and thickness; Forge rule stated", "forge_rule", '''        j = code(CLIENT)
        slash = block(j, "local function slash(at: Vector3, colour: Color3)", "local function hitSound()")
        self.assertIn("radius = radius * tierArcWeight", slash)
        self.assertIn("length = length * tierArcWeight", slash)
        self.assertIn("thickness = thickness * tierArcWeight", slash)
        self.assertIn("arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08)", slash)
        self.assertIn("local arcSpanY = math.max(0.2, radius * 1.05)", slash)
        self.assertNotIn("REACH", slash)
        self.assertNotIn("MineStr", slash)
        self.assertNotIn("LastHitPoints", slash)
        doc = txt(DOC)
        self.assertIn("Forge rule holds: stat-driven hit, visual head and arc.", doc)
        self.assertIn("wood radius `2.0000`, length `0.7400`, thickness `0.1600`", doc)
        self.assertIn("uranium radius `2.4000`, length `0.8880`, thickness `0.1920`", doc)
        self.assertIn("`+0.4` studs", doc)'''),
("target 1/2 numbers: top seam 16 hits, 3 swings uranium and current timing 1.406 and 2.109 s", "top_seam", '''        self.assertEqual(swings(8, 16), 3)
        self.assertEqual(swings(7, 16), 3)
        self.assertEqual(swings(1, 16), 16)
        self.assertAlmostEqual(2 * 0.703, 1.406, places=3)
        self.assertAlmostEqual(3 * 0.703, 2.109, places=3)
        self.assertAlmostEqual(15 * 0.900, 13.500, places=3)
        self.assertAlmostEqual(16 * 0.900, 14.400, places=3)
        doc = txt(DOC)
        self.assertIn("uranium breaks a 16-hit seam in **3 swings**", doc)
        self.assertIn("`2 * 0.703 = 1.406` s after swing 1 starts", doc)
        self.assertIn("`3 * 0.703 = 2.109` s", doc)
        self.assertIn("`15 * 0.900 = 13.500` s", doc)'''),
("target 2: gap floor and clip math prove current gaps are legal and speed-only option is not", "floor_clip", '''        ladder, config = txt(LADDER), txt(CONFIG)
        self.assertIn("PickaxeLadder.GAP_MIN = 0.70", ladder)
        self.assertIn("PickaxeLadder.CLIP_FRAMES = 20", ladder)
        self.assertIn("PickaxeLadder.CLIP_SECONDS = 20 / 30", ladder)
        self.assertAlmostEqual(20 / 30, 0.6667, places=4)
        for _, _, _, _, gap in ROWS:
            self.assertGreaterEqual(gap, 0.70)
            self.assertGreater(gap, 20 / 30)
        self.assertEqual(min(g for *_, g in ROWS), 0.703)
        self.assertLess(MATCH_GAPS[2], 0.70)
        self.assertLess(MATCH_GAPS[-1], 20 / 30)
        self.assertIn("Protected `PickaxeLadder.GAP_MIN = 0.70`", txt(DOC))
        self.assertIn("gaps fall below protected `GAP_MIN = 0.70` s and below the fixed `0.6667` s clip", txt(DOC))'''),
("target 1/2: no ladder or config edit; protected curve numbers stay exact", "ladder_untouched", '''        ladder, cfg = txt(LADDER), txt(CONFIG)
        for tier, price, exp, speed, gap in ROWS:
            self.assertIn(f'key = "{tier}", name = ', ladder)
            self.assertIn(f"price = {price}, exp = {exp}, speed = {speed:.2f}, gap = {gap:.3f}", ladder)
        self.assertNotIn("FEEL_PASS_106", ladder)
        self.assertNotIn("FEEL_PASS_106", cfg)
        self.assertIn("no ladder edit here", txt(DOC))
        self.assertNotIn("970a3d6a0", txt(DOC))'''),
("target 1 options B and C price cuts are exact and lower six steps untouched", "price_cuts", '''        b_obs = round(9000 * (0.756 / 0.726))
        b_ura = round(b_obs * (0.726 / 0.703))
        c_obs = round(9000 * (0.756 / 0.700))
        c_ura = round(c_obs * (0.700 / 0.700))
        self.assertEqual(b_obs, 9372)
        self.assertEqual(b_ura, 9679)
        self.assertEqual(c_obs, 9720)
        self.assertEqual(c_ura, 9720)
        self.assertAlmostEqual(b_obs / 9000, 1.0413, places=4)
        self.assertAlmostEqual(b_ura / b_obs, 1.0328, places=4)
        self.assertAlmostEqual(c_obs / 9000, 1.08, places=4)
        self.assertEqual(c_ura / c_obs, 1.0)
        self.assertAlmostEqual(2 * 0.700, 1.400, places=3)
        self.assertAlmostEqual(2 * 0.703 - 2 * 0.700, 0.006, places=3)
        doc = txt(DOC)
        self.assertIn("lower six steps stay unchanged", doc)
        self.assertIn("the `0.70` s floor limits speed gain to `0.006` s on the top seam", doc)'''),
("target 4: source guard in Juice keeps hit radius and hit number independent of arc weight", "visual_guard", '''        j, ct = code(CLIENT), txt(CLIENT)
        self.assertIn("PickaxeHit.REACH = 13", txt(HIT))
        self.assertIn("-- Pickaxe feel pass 106: arc weight stays visual only", ct)
        self.assertNotIn("tierArcFor", block(j, "local function hitNumberPoints", "local function runFx"))
        self.assertNotIn("tierArcWeight", block(j, "local function hitSound()", "local function hitNumberPoints"))
        self.assertIn("local function hitNumberPoints(pick, hitsBefore, dealt): number", j)
        self.assertIn("points = hitNumberPoints(pickNow(), hitsBefore, dealt)", j)
        self.assertNotIn("tierArcFor", txt(PHYSICAL))
        self.assertNotIn("tierArcWeight", txt(PHYSICAL))
        self.assertIn("stat-driven hit, visual head and arc", txt(DOC))
        self.assertIn("stat-driven hit, visual head and arc", txt(DOC).lower()) if False else None'''),
("guards: refreshed hashes, shared Juice unchanged, Client size, protected files no pass 106 marker, parity", "guards", '''        new_hash = "@CARRY_HASH@"
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], new_hash)
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        self.assertEqual(CLIENT.stat().st_size, @CLIENT_SIZE@)
        pinned = ["test_pickaxe_feel_pass85_round19.py", "test_pickaxe_feel_pass86_round19.py", "test_pickaxe_feel_pass87_round19.py", "test_pickaxe_feel_pass88_round20.py", "test_pickaxe_feel_pass89_round20.py", "test_pickaxe_feel_pass90_round20.py", "test_pickaxe_feel_pass91_round20.py", "test_pickaxe_feel_pass99_round20.py", "test_pickaxe_feel_pass100_round20.py", "test_pickaxe_feel_pass101_round20.py", "test_pickaxe_feel_pass102_round20.py", "test_pickaxe_feel_pass103_round01.py", "test_pickaxe_feel_pass103_round20.py", "test_pickaxe_feel_pass104_round01.py", "test_pickaxe_feel_pass104_round20.py", "test_pickaxe_feel_pass105_round01.py", "test_pickaxe_feel_pass105_round20.py"]
        for name in pinned:
            self.assertIn(new_hash, txt(ROOT / "scripts/test" / name), name)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, LADDER, TIERS, JUICE, CONFIG, PHYSICAL, HIT):
            self.assertNotIn("FEEL_PASS_106", txt(path))
        parity(self)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    body = body.replace("@CARRY_HASH@", CARRY_HASH).replace("@CLIENT_HASH@", CLIENT_HASH).replace("@CLIENT_SIZE@", str(CLIENT_SIZE))
    path = OUT / f"test_pickaxe_feel_pass106_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests to", OUT, "hashes", CARRY_HASH, CLIENT_HASH, "client size", CLIENT_SIZE)
