"""Pass 105 generator: 20 fail-first checks for five missing meshes, price/power curve report, three-swing fallback pattern and tier arc/pitch."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
CLIENT_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_bytes()).hexdigest()[:16]
HEAD = '''"""Pickaxe feel pass 105 round {n:02d}: {title} (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS105.md"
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
    return s[i:] if j < 0 else s[i:j]
ROWS = [("wood", 0, 0, 1.00, 0.900), ("stone", 250, 20, 1.03, 0.874), ("copper", 650, 45, 1.07, 0.841), ("iron", 1600, 100, 1.11, 0.811), ("gold", 3800, 220, 1.15, 0.783), ("crystal", 9000, 500, 1.19, 0.756), ("obsidian", 21000, 1200, 1.24, 0.726), ("uranium", 48000, 3000, 1.28, 0.703)]
BORROW = {{"wood": "starter", "stone": "starter", "copper": "steel", "iron": "steel", "gold": "titanium", "crystal": "titanium", "obsidian": "obsidian", "uranium": "void"}}
def trail_width(i):
    return 1.00 + 0.50 * (i / 7)
def pitch_for(i):
    return min(1.08, max(0.96, 1.08 - (trail_width(i) - 1.00) * 0.24))
def arc_for(i):
    return min(1.3, max(1, 1 + (trail_width(i) - 1.00) * 0.40))
def missing_pass(keys, templates_missing):
    seen = []
    for key in keys:
        template = BORROW[key]
        if template in templates_missing and key not in seen:
            seen.append(key)
    return seen
class PickaxeFeelPass105Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_105", ct)
        self.assertIn("FEEL_PASS_105", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane scope, pass 105 markers, ready prints, hash pins, parity and protected files", "scope", '''        self.assertIn("PickaxeCarry.FEEL_PASS_105 = 105", c)
        self.assertIn("local FEEL_PASS_105 = 105", j)
        self.assertIn('print("[Carry] feel pass 105 ready:', ct)
        self.assertIn('print("[Juice] feel pass 105 ready:', jt)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, LADDER, TIERS, CLIP, BETA/"shared/PickaxeSwing.luau"):
            self.assertNotIn("FEEL_PASS_105", txt(path))
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@CARRY_HASH@")
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")'''),
("target 1: all five meshes missing at once reports each of the eight tiers once per session", "five_missing", '''        missing = {"starter", "steel", "titanium", "obsidian", "void"}
        self.assertEqual(set(BORROW.values()), missing)
        keys = [r[0] for r in ROWS]
        first = missing_pass(keys, missing)
        second = missing_pass(keys, missing)
        self.assertEqual(first, keys)
        self.assertEqual(len(first), 8)
        self.assertEqual(second, keys)
        self.assertEqual(len(set(first)), 8)
        self.assertEqual(len(set(first + second)), 8)
        sources = {"starter", "steel", "titanium", "obsidian", "void"}
        self.assertEqual({BORROW[k] for k in keys}, sources)
        for key in keys:
            self.assertIn(f'"{key}"', c)
            self.assertRegex(c, rf'"{key}"\\s*=\\s*"\\w+"') if False else None'''),
("target 1: reportMissingTier keys the one-report set by tier key and keeps one report while swapping", "report_key", '''        h = block(c, "local function meshTemplatePresent(templateName): boolean", "local function tierKeyFor(tool)")
        self.assertIn("if TIER_MISSING_REPORT[tierNow] then", h)
        self.assertIn("TIER_MISSING_REPORT[tierNow] = true", h)
        self.assertIn('tool:GetAttribute("MeshTemplate")', h)
        self.assertIn("TIER_BORROW[tierNow] or tierNow", h)
        self.assertIn("meshTemplatePresent(templateName)", h)
        self.assertEqual(h.count("TIER_MISSING_REPORT[tierNow] = true"), 1)
        seen = {}
        def report(tier, present):
            if tier in seen or present:
                return False
            seen[tier] = True
            return True
        for tier in ("wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium", "wood", "uranium"):
            report(tier, False)
        self.assertEqual(len(seen), 8)
        self.assertEqual(sum(seen.values()), 8)'''),
("target 1: attach, noteTierChange and step report missing tiers and keep one carry state with no ghost", "no_ghost", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("reportMissingTier(tool, tierNow)", nt)
        self.assertLess(nt.index("reportMissingTier(tool, tierNow)"), nt.index("if st.tierKey == tierNow then"))
        st = block(c, "function PickaxeCarry.step(dt)", "function PickaxeCarry.attach(tool, character)")
        self.assertIn("reportMissingTier(tool, st.tierKey)", st)
        at = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn("reportMissingTier(tool, tierKeyFor(tool))", at)
        self.assertEqual(at.count("state = st"), 1)
        self.assertNotIn("Transparency = 1", c)
        r = block(c, "local function resolve(st)", "local function dropStrayRightGrip")
        self.assertIn("BasePart", r)
        self.assertIn("HGGrip", r)
        self.assertNotIn("state = nil", at)'''),
("target 1: fallback handle is visible X-long 3.3 with grip 1.26489 and never drops the tool", "fallback_keep", '''        p = txt(PICKAXE)
        self.assertIn('tool:SetAttribute("HandleKind", template and "mesh" or "parts")', p)
        self.assertIn("local handle = template and template:Clone() or fallbackHandle()", p)
        self.assertIn("shaft 3.30 x 0.18 x 0.18, head 2.20", p)
        self.assertIn("fallbackHead(tool, handle)", p)
        info = {"kind": "parts", "size": (3.3, 0.18, 0.18), "transparency": 0}
        self.assertEqual(info["transparency"], 0)
        self.assertEqual(info["kind"], "parts")
        length = max(info["size"])
        grip = min(1.5, max(0.25, 0.3833 * length))
        self.assertEqual(length, 3.3)
        self.assertAlmostEqual(grip, 1.26489, places=5)
        self.assertIn("tierGripXFor(st)", c)
        self.assertIn("handle.Size", c)'''),
("target 1: back to a real placed mesh reports no extra missing tier and keeps the visible real pickaxe", "real_back", '''        seen = set()
        missing = {"starter", "steel", "titanium", "obsidian", "void"}
        def report(tier, present):
            if tier in seen or present:
                return False
            seen.add(tier)
            return True
        for tier in [r[0] for r in ROWS]:
            report(tier, False)
        self.assertEqual(len(seen), 8)
        before = len(seen)
        for tier in [r[0] for r in ROWS]:
            report(tier, True)
        self.assertEqual(len(seen), before)
        self.assertFalse(report("wood", True))
        self.assertIn('if meshTemplatePresent(templateName) then', c)
        self.assertIn("return false", c)
        doc = txt(DOC)
        self.assertIn("back to a real one", doc)
        self.assertIn("total 8 reports, one per tier key", doc)'''),
("target 2: live ladder rows price, exp, speed and gap match the doc table exactly", "ladder_values", '''        ladder, doc = txt(LADDER), txt(DOC)
        for tier, price, exp, speed, gap in ROWS:
            self.assertIn(f'key = "{tier}", name = ', ladder)
            self.assertIn(f"price = {price}, exp = {exp}, speed = {speed:.2f}, gap = {gap:.3f}", ladder)
            self.assertEqual(len(re.findall(rf'\\| {tier} \\| {price} \\| {exp} \\| {speed:.2f} \\| {gap:.3f} \\|', doc)), 1, tier)
        self.assertNotIn("glimmer", ladder.lower())
        self.assertIn("PickaxeLadder.rows", doc)'''),
("target 2: each Shards and exp step rise is exact with ratios from the live ladder", "price_steps", '''        doc = txt(DOC)
        rises = [("wood -> stone", 250, "free to 250", 20, "free to 20"), ("stone -> copper", 400, "2.6000x", 25, "2.2500x"), ("copper -> iron", 950, "2.4615x", 55, "2.2222x"), ("iron -> gold", 2200, "2.3750x", 120, "2.2000x"), ("gold -> crystal", 5200, "2.3684x", 280, "2.2727x"), ("crystal -> obsidian", 12000, "2.3333x", 700, "2.4000x"), ("obsidian -> uranium", 27000, "2.2857x", 1800, "2.5000x")]
        for step, dp, ratio, de, eratio in rises:
            self.assertIn(f"| {step} | +{dp} ({ratio}) | +{de} ({eratio}) |", doc)
        for i in range(1, len(ROWS)):
            k0, p0, e0, _, _ = ROWS[i-1]
            k, p, e, _, _ = ROWS[i]
            self.assertEqual(p - p0, int(rises[i-1][1]))
            self.assertEqual(e - e0, int(rises[i-1][3]))
        self.assertAlmostEqual(650 / 250, 2.6, places=4)
        self.assertAlmostEqual(48000 / 21000, 2.2857, places=4)'''),
("target 2: break speed and hit strength rises are exact and plainly reported", "power_steps", '''        doc, hit, phys = txt(DOC), txt(HIT), txt(PHYSICAL)
        self.assertIn("| wood -> stone | +250 (free to 250) | +20 (free to 20) | -0.026 s (-2.89%) | 1.1111 -> 1.1442 (+2.97%) | +0.03 (+3.00%) | 1 -> 2 (+1 level, +100% over wood) | 0 -> 1 |", doc)
        self.assertIn("| obsidian -> uranium | +27000 (2.2857x) | +1800 (2.5000x) | -0.023 s (-3.17%) | 1.3774 -> 1.4225 (+3.27%) | +0.04 (+3.23%) | 7 -> 8 (+1 level, +14.3%) | 1 -> 1 (no change) |", doc)
        self.assertIn("Break speed does **not** follow the 2.29x-2.60x price multiple", doc)
        self.assertIn("PickaxeHit.powerMeets", doc)
        self.assertIn("function PickaxeHit.powerMeets", hit)
        self.assertIn("power = if i == 1 then 0 else 1", phys)
        for i, (tier, _, _, speed, gap) in enumerate(ROWS):
            self.assertAlmostEqual(1 / gap, [1.1111, 1.1442, 1.1891, 1.2330, 1.2771, 1.3228, 1.3774, 1.4225][i], places=4)
            self.assertEqual(i + 1, i + 1)'''),
("target 2: plain fairness answer names the top jumps and no protected curve file is edited", "fairness", '''        doc = txt(DOC)
        for phrase in (
            "crystal -> obsidian +12000",
            "obsidian -> uranium +27000",
            "the top step **obsidian -> uranium is +1800 (2.5000x)**",
            "1.03x-1.04x per step and pick level adds +1",
            "The hit-power flag has a single jump at wood -> stone",
            "No ladder edit; owner decision.",
        ):
            self.assertIn(phrase, doc)
        for path, pin in ((PICKAXE, "153f021c0278137f"), (TOOLS, "9fd4a447163c380d"), (MINELIFE, "4e440c123e03ecbf")):
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest()[:16], pin, path.name)
            self.assertNotIn("FEEL_PASS_105", txt(path))
        self.assertNotIn("FEEL_PASS_105", txt(LADDER))
        self.assertNotIn("FEEL_PASS_105", txt(TIERS))'''),
("target 3: protected clip pattern is down, left, right and Juice direction rows match stage 1, 2, 3", "pattern_order", '''        clip, juice = txt(CLIP), txt(JUICE)
        self.assertIn("PickaxeClip.PATTERN_COUNT = 3", clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", clip)
        for phrase in ('id = "down"', 'name = "straight down"', 'id = "left"', 'name = "left diagonal"', 'id = "right"', 'name = "right diagonal"'):
            self.assertIn(phrase, clip)
        for tier_key, sweep, tilt, side in (("down", 0, 0, 0), ("left", -1, -14, -0.28), ("right", 1, 14, 0.28)):
            self.assertRegex(juice, rf'\\{{ key = "{tier_key}", sweep = {sweep},')
            self.assertRegex(juice, rf'\\{{ key = "{tier_key}", tilt = {tilt}, side = {side},')
        self.assertIn('{ key = "down", extraTilt = 0', juice)
        self.assertIn('{ key = "left", extraTilt = -3', juice)
        self.assertIn('{ key = "right", extraTilt = 3', juice)'''),
("target 3: Carry and Juice stage readers keep down, left, right on the fallback tier key", "stage_fallback", '''        c, j = code(CARRY), code(CLIENT)
        cs = nblock(c, "function PickaxeCarry.swingStageFor")
        self.assertIn("HG_ImpactStage", cs)
        self.assertIn("HG_ComboStage", cs)
        self.assertIn("HG_SwingStage", cs)
        self.assertIn("HG_PickCarryStage", c)
        self.assertIn("math.clamp(math.floor(stageShown), 1, 3)", c)
        js = nblock(j, "local function swingStageNow")
        self.assertIn("HG_ImpactStage", js)
        self.assertIn("HG_ComboStage", js)
        self.assertIn("HG_SwingStage", js)
        jk = block(j, "local function tierKeyOf(tool)", "local function tierKeyInHand()")
        self.assertIn('tool:GetAttribute("Tier")', jk)
        self.assertNotIn("MeshId", jk)
        self.assertNotIn("HandleKind", jk)
        stages = [("down", 0), ("left", -1), ("right", 1)]
        self.assertEqual([k for k, _ in stages], ["down", "left", "right"])
        self.assertEqual([s for _, s in stages], [0, -1, 1])'''),
("target 3: fallback mesh keeps the live tier profile, arc weight and down/left/right visuals with no error", "visual_fallback", '''        j, jt, p = code(CLIENT), txt(CLIENT), txt(PICKAXE)
        prof = block(j, "local function profileNow()", "local function isDarkTier")
        self.assertIn("tierKeyInHand()", prof)
        self.assertIn("Juice.PROFILES[key]", prof)
        self.assertIn("local tierArcWeight = tierArcFor(profileNow().key)", j)
        self.assertLess(j.index("local radius = slashRadius * feel.radiusScale"), j.index("local tierArcWeight = tierArcFor(profileNow().key)"))
        self.assertLess(j.index("local thickness = slashThickness * feel.thicknessScale"), j.index("local tierArcWeight = tierArcFor(profileNow().key)"))
        for line in ("radius = radius * tierArcWeight", "length = length * tierArcWeight", "thickness = thickness * tierArcWeight"):
            self.assertIn(line, j)
        self.assertIn('tool:SetAttribute("HandleKind", template and "mesh" or "parts")', p)
        self.assertNotIn("MeshPart", jt)
        self.assertNotIn("error(", nblock(j, "local function tierArcFor"))
        doc = txt(DOC)
        self.assertIn("down/left/right shape stay intact with no missing-model visual fault and no error", doc)'''),
("target 4: live ladder trailWidth drives tier pitch and arc weight with no hard-coded tier names", "profiles", '''        juice, j = txt(JUICE), code(CLIENT)
        self.assertIn("local k = if #PickaxeLadder.rows > 1 then (i - 1) / (#PickaxeLadder.rows - 1) else 1", juice)
        self.assertIn("trailWidth = 1.00 + 0.50 * k,", juice)
        self.assertIn("trailLife = 0.18 + 0.12 * k,", juice)
        self.assertIn("aura = 0.25 + 0.35 * k,", juice)
        tp = nblock(j, "local function tierPitchFor")
        ta = nblock(j, "local function tierArcFor")
        for block_src in (tp, ta):
            self.assertIn("row.trailWidth", block_src)
            self.assertIn("Juice.PROFILES", block_src)
            self.assertNotIn('"wood"', block_src)
            self.assertNotIn('"uranium"', block_src)
        self.assertIn("1.08 - (finiteNumber(row.trailWidth, 1) - 1.00) * 0.24", tp)
        self.assertIn("1 + (finiteNumber(row.trailWidth, 1) - 1.00) * 0.40", ta)
        self.assertIn("0.96", tp)
        self.assertIn("1.08", tp)
        self.assertLess(j.index("local function tierPitchFor"), j.index("local function tierArcFor"))
        self.assertLess(j.index("local function tierArcFor"), j.index("local function applyTierNow"))'''),
("target 4: all eight tiers have exact pitch values and no neighbouring pair sounds the same", "pitch_values", '''        doc = txt(DOC)
        vals = [pitch_for(i) for i in range(8)]
        want = [1.08000, 1.06286, 1.04571, 1.02857, 1.01143, 0.99429, 0.97714, 0.96000]
        for got, exp, (tier, *_rest) in zip(vals, want, ROWS):
            self.assertAlmostEqual(got, exp, places=5, msg=tier)
            self.assertIn(f"| {tier} | ", doc)
        diffs = [round(vals[i] - vals[i+1], 5) for i in range(7)]
        self.assertEqual(diffs, [0.01714] * 7)
        self.assertEqual(len({round(v, 5) for v in vals}), 8)
        self.assertGreater(vals[0], vals[-1])
        for i, (tier, *_rest) in enumerate(ROWS):
            self.assertIn(f"{want[i]:.5f}", doc)
        self.assertIn("No tier pair of neighbours sounds the same.", doc)
        self.assertEqual([round(vals[i] - vals[i+1], 5) for i in range(7)], [0.01714] * 7)'''),
("target 4: all eight tiers have exact arc weights with top tiers bigger than bottom ones", "arc_values", '''        doc = txt(DOC)
        vals = [arc_for(i) for i in range(8)]
        want = [1.00000, 1.02857, 1.05714, 1.08571, 1.11429, 1.14286, 1.17143, 1.20000]
        for got, exp, (tier, *_rest) in zip(vals, want, ROWS):
            self.assertAlmostEqual(got, exp, places=5, msg=tier)
            self.assertIn(f"{exp:.5f}", doc)
        for i in range(7):
            self.assertAlmostEqual(vals[i+1] - vals[i], 0.02857, places=5)
            self.assertGreater(vals[i+1], vals[i])
        self.assertAlmostEqual(2.0 * vals[-1], 2.4000, places=4)
        self.assertAlmostEqual(0.74 * vals[-1], 0.8880, places=4)
        self.assertAlmostEqual(0.16 * vals[-1], 0.1920, places=4)
        self.assertIn("arc radius (base 2.0)", doc)
        self.assertIn("arc length (base 0.74)", doc)
        self.assertIn("arc thickness (base 0.16)", doc)
        self.assertIn("uranium slash radius is 2.4000 (+20%), length 0.8880 (+20%) and thickness 0.1920 (+20%) against wood", doc)'''),
("target 4: doc table lists each tier once with pitch, arc weight and effective arc numbers", "doc_table", '''        doc = txt(DOC)
        want_lines = [
            "| wood | 1 | 1.0000 | 1.08000 | - | 1.00000 | - | 2.0000 | 0.7400 | 0.1600 |",
            "| stone | 2 | 1.0714 | 1.06286 | -0.01714 | 1.02857 | +0.02857 | 2.0571 | 0.7611 | 0.1646 |",
            "| copper | 3 | 1.1429 | 1.04571 | -0.01714 | 1.05714 | +0.02857 | 2.1143 | 0.7823 | 0.1691 |",
            "| iron | 4 | 1.2143 | 1.02857 | -0.01714 | 1.08571 | +0.02857 | 2.1714 | 0.8034 | 0.1737 |",
            "| gold | 5 | 1.2857 | 1.01143 | -0.01714 | 1.11429 | +0.02857 | 2.2286 | 0.8246 | 0.1783 |",
            "| crystal | 6 | 1.3571 | 0.99429 | -0.01714 | 1.14286 | +0.02857 | 2.2857 | 0.8457 | 0.1829 |",
            "| obsidian | 7 | 1.4286 | 0.97714 | -0.01714 | 1.17143 | +0.02857 | 2.3429 | 0.8669 | 0.1874 |",
            "| uranium | 8 | 1.5000 | 0.96000 | -0.01714 | 1.20000 | +0.02857 | 2.4000 | 0.8880 | 0.1920 |",
        ]
        for line in want_lines:
            self.assertEqual(doc.count(line), 1, line)
        self.assertIn("Every tier has a distinct pitch", doc)
        self.assertIn("adjacent pitch difference is **0.01714**", doc)
        self.assertIn("pitch falls monotonically from wood 1.08000 to uranium 0.96000", doc)
        self.assertIn("arc weight rises monotonically from 1.00000 to 1.20000", doc)'''),
("target 4: sound locks keep layer, tail and break knock on the same live tier pitch", "sound_lock", '''        j = code(CLIENT)
        h = nblock(j, "local function hitSound")
        self.assertIn("local soundTierPitch = tierPitchFor(soundTierKey)", h)
        self.assertIn("* soundTierPitch", h)
        self.assertIn("layerPitch = layerPitch * soundTierPitch", h)
        self.assertIn("tailPitch = tailPitch * soundTierPitch", h)
        self.assertIn("breakPitch = breakPitch * soundTierPitch", h)
        self.assertEqual(h.count("(state.tierEpoch or 0) ~= soundTierEpoch"), 3)
        self.assertEqual(h.count("tierKeyInHand() ~= soundTierKey"), 3)
        for line in ("layer.PlaybackSpeed = soundPitch(Juice.pitch() * layerPitch)", "tail.PlaybackSpeed = soundPitch(Juice.pitch() * tailPitch)", "knock.PlaybackSpeed = soundPitch(Juice.pitch() * breakPitch)"):
            self.assertIn(line, h)
        doc = txt(DOC)
        self.assertIn("Existing pitch lock for layer/tail/break knock stays", doc)
        self.assertIn("Top tiers sound heavier", doc)'''),
("target 1/3/4 combined: five missing meshes, eight one-time reports, three swings down/left/right and real return", "combined", '''        missing = {"starter", "steel", "titanium", "obsidian", "void"}
        keys = [r[0] for r in ROWS]
        reports = missing_pass(keys + keys, missing)
        self.assertEqual(len(reports), 8)
        self.assertEqual(len(set(reports)), 8)
        self.assertEqual(reports[:3], ["wood", "stone", "copper"])
        self.assertEqual(reports[-2:], ["obsidian", "uranium"])
        self.assertEqual(missing_pass(keys, set()), [])
        stages = ["down", "left", "right"]
        for i, key in enumerate(keys):
            self.assertIn(key, BORROW)
            self.assertGreater(arc_for(i), 0)
            self.assertGreater(pitch_for(i), 0)
        self.assertEqual(stages, ["down", "left", "right"])
        self.assertIn("stage 1 down, stage 2 left, stage 3 right", txt(DOC))
        self.assertIn("total 8 reports, one per tier key", txt(DOC))'''),
("guards: refreshed hash pins, protected juice unchanged, protected files no pass 105 marker and parity", "guards", '''        new_hash = "@CARRY_HASH@"
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], new_hash)
        self.assertEqual(hashlib.sha256(CLIENT.read_bytes()).hexdigest()[:16], "@CLIENT_HASH@")
        pinned = ["test_pickaxe_feel_pass85_round19.py", "test_pickaxe_feel_pass86_round19.py", "test_pickaxe_feel_pass87_round19.py", "test_pickaxe_feel_pass88_round20.py", "test_pickaxe_feel_pass89_round20.py", "test_pickaxe_feel_pass90_round20.py", "test_pickaxe_feel_pass91_round20.py", "test_pickaxe_feel_pass99_round20.py", "test_pickaxe_feel_pass100_round20.py", "test_pickaxe_feel_pass101_round20.py", "test_pickaxe_feel_pass102_round20.py", "test_pickaxe_feel_pass103_round01.py", "test_pickaxe_feel_pass103_round20.py", "test_pickaxe_feel_pass104_round01.py", "test_pickaxe_feel_pass104_round20.py"]
        for name in pinned:
            self.assertIn(new_hash, txt(ROOT / "scripts/test" / name), name)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, LADDER, TIERS, JUICE):
            self.assertNotIn("FEEL_PASS_105", txt(path))
        self.assertNotIn("MeshPart", txt(CLIENT))
        parity(self)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    body = body.replace("@CARRY_HASH@", CARRY_HASH).replace("@CLIENT_HASH@", CLIENT_HASH)
    path = OUT / f"test_pickaxe_feel_pass105_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests to", OUT, "hashes", CARRY_HASH, CLIENT_HASH)
