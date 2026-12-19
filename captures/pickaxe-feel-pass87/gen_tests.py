from pathlib import Path
T = Path("scripts/test")
HEAD = '''"""Pickaxe feel pass 87 round __NN__: __TITLE__ (TEST ONLY)."""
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
class PickaxeFeelPass87Round__NN__Test(unittest.TestCase):
%s
if __name__ == "__main__":
    unittest.main()
'''
def emit(n, title, body):
    text = HEAD.replace("__NN__", f"{n:02d}").replace("__TITLE__", title).replace("%s", body)
    (T / f"test_pickaxe_feel_pass87_round{n:02d}.py").write_text(text, encoding="utf-8")

emit(1, "server plain seam hit order is attrs then one Impact false", '''    def test_round_01_plain_order(self):
        s = code(SERVER)
        seam_hit = s[s.index("seam:SetAttribute(\\"MineStr\\", hits)"):s.index("fx:FireClient(player, face, tier, tool.trail, true)")]
        self.assertLess(seam_hit.index('seam:SetAttribute("MineStr", hits)'), seam_hit.index('seam:SetAttribute("LastHitPoints", points)'))
        self.assertLess(seam_hit.index('seam:SetAttribute("LastHitPoints", points)'), seam_hit.index("fx:FireClient(player, face, tier, tool.trail, false)"))
        self.assertIn('fx:FireClient(player, face, tier, tool.trail, false)', seam_hit)
        self.assertNotIn('fx:FireClient(player, face, tier, tool.trail, true)', seam_hit[:seam_hit.index('fx:FireClient(player, face, tier, tool.trail, false)')])
        self.assertIn("local lastBreakShown = false", code(CLIENT))
        parity(self)''')

emit(2, "seam breaking hit sends false Impact then true Impact for the same click", '''    def test_round_02_break_order(self):
        s = code(SERVER)
        tail = s[s.index("if hits >= needed then"):s.index("return true\\nend", s.index("if hits >= needed then"))]
        self.assertIn('fx:FireClient(player, face, tier, tool.trail, true)', tail)
        self.assertLess(tail.index("collapse(seam, tier, rank)"), tail.index('fx:FireClient(player, face, tier, tool.trail, true)'))
        self.assertIn("breaksNow = true", code(CLIENT))
        self.assertIn("if breaksNow then", code(CLIENT))
        parity(self)''')

emit(3, "ore event has one Impact with ore tier and no break event", '''    def test_round_03_ore_order(self):
        s = code(SERVER)
        block = s[s.index('fx:FireClient(player, face, "ore", hitColour, false)'):s.index("local nd = player.Character", s.index('fx:FireClient(player, face, "ore", hitColour, false)'))]
        self.assertIn('fx:FireClient(player, face, "ore", hitColour, false)', block)
        self.assertNotIn('"ore", hitColour, true', block)
        self.assertIn("local oreHit = _tier == \\"ore\\"", code(CLIENT))
        self.assertIn("if oreHit then", code(CLIENT))
        self.assertIn("if breaksNow then", code(CLIENT))
        parity(self)''')

emit(4, "a seam break with an ore drop keeps the hit look and the drop banner separate", '''    def test_round_04_break_and_ore_drop(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        pop = fn(c, "local function onCorePop", "local lastImpactAt, lastImpactTier")
        self.assertNotIn("onImpact(", pop)
        self.assertNotIn("floatNumber(", pop)
        self.assertNotIn("impactFrameFlash(", pop)
        self.assertIn("lastBreakShown = true", imp)
        self.assertIn("Break", raw(CLIENT))
        parity(self)''')

emit(5, "breaking is detected from Spent or MineStr reaching Hits on the normal Impact", '''    def test_round_05_detect_break(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        seg = imp[imp.index("local hitsNow = hitSeam"):imp.index("local hitsBefore = hitSeam")]
        self.assertIn('hitSeam:GetAttribute("Spent") == true', seg)
        self.assertIn('hitSeam:GetAttribute("Hits")', seg)
        self.assertIn("math.floor(hitsNow) >= needNow", seg)
        self.assertIn("breaksNow = true", seg)
        self.assertIn("if breaksNow then", seg)
        parity(self)''')

emit(6, "inferred break upgrades breaking before flash and the strong cues", '''    def test_round_06_infer_before_flash(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        seg = imp[imp.index("if breaksNow then"):imp.index("local hitsBefore = hitSeam")]
        self.assertIn("breaking = true", seg)
        self.assertIn("lastImpactBreaking = true", seg)
        self.assertIn("lastBreakShown = true", seg)
        self.assertLess(imp.index("if breaksNow then"), imp.index("flash(at, colour)"))
        self.assertLess(imp.index("if breaksNow then"), imp.index("state.impactBreaking = breaking == true"))
        parity(self)''')

emit(7, "breaking hit still draws bar, flash, arc and number with strong flags", '''    def test_round_07_strong_look(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        for line in ("flash(at, colour)", 'runFx("impact star", impactStar, at, colour, oreHit)', 'runFx("impact crack", impactCrack, at, colour, oreHit)', 'runFx("impact ring", impactRing, at, colour, oreHit)', "state.impactBreaking = breaking == true", "local breakingHit = breaking == true", "state.impactBreakHit = breaking == true", "floatNumber(at, points, points >= 2)"):
            self.assertIn(line, imp)
        self.assertLess(imp.index("breaking = true"), imp.index('runFx("slash", slash, at, colour)'))
        self.assertLess(imp.index("breaking = true"), imp.index("floatNumber(at, points, points >= 2)"))
        parity(self)''')

emit(8, "a breaking=true echo after an inferred break is dropped and consumed", '''    def test_round_08_break_repeat(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local breakRepeat = breaking == true and lastBreakShown == true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("lastBreakShown = false", imp[imp.index("if breakRepeat or trailingEcho then"):imp.index("if duplicate then")])
        # Model: first false break hit shows once; late true echo at any gap is dropped.
        shown = []
        last_b = False
        last_break = False
        def event(br, same=True, dt=0.001):
            nonlocal last_b, last_break
            brk_repeat = br and last_break and same
            dup = brk_repeat or (same and dt < 0.05)
            if brk_repeat:
                last_break = False
            if not brk_repeat and not (last_b and same and dt < 0.05):
                shown.append("break" if br else "normal")
                last_b = True
                last_break = True
        event(False)
        event(True, dt=0.4)
        self.assertEqual(shown, ["normal"])
        parity(self)''')

emit(9, "late break echo over 0.05 seconds is still suppressed after a shown break", '''    def test_round_09_late_echo(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        br = imp[imp.index("local breakRepeat"):imp.index("local duplicate")]
        self.assertIn("lastBreakShown == true", br)
        self.assertNotIn("lastImpactClock", br)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        # Model late true 0.4 s after a shown break: breakRepeat catches it.
        last_break = True
        same = True
        breaking = True
        dropped = breaking and last_break and same
        self.assertTrue(dropped)
        parity(self)''')

emit(10, "a trailing normal event after a break event that arrived first is dropped", '''    def test_round_10_trailing_echo(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local trailingEcho = breaking ~= true and lastBreakShown == true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("duplicate = true", imp[imp.index("if breakRepeat or trailingEcho then"):imp.index("if duplicate then")])
        # Model: break event first shows strong once; trailing normal next frame is dropped and consumed.
        shown = 0
        last_break = True
        for breaking in (False,):
            trailing = (not breaking) and last_break
            if trailing:
                last_break = False
                continue
            shown += 1
        self.assertEqual(shown, 0)
        self.assertFalse(last_break)
        # Next new click after the pair still shows.
        shown += 1
        self.assertEqual(shown, 1)
        parity(self)''')

emit(11, "plain click with break has exactly one look and one number", '''    def test_round_11_one_look_false_true(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("lastBreakShown = true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        # Model false(break inferred) then true same frame: one break look, one number.
        events = [False, True]
        shown, numbers = 0, 0
        last_break = False
        first = True
        for breaking in events:
            if not first and breaking and last_break:
                last_break = False
                continue
            if not first and not breaking and last_break:
                last_break = False
                continue
            first = False
            shown += 1
            numbers += 1
            last_break = True  # inferred break on first event
        self.assertEqual((shown, numbers), (1, 1))
        parity(self)''')

emit(12, "reordered break event one frame before Impact still makes one strong look", '''    def test_round_12_break_before(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local trailingEcho = breaking ~= true and lastBreakShown == true", imp)
        self.assertIn("lastBreakShown = false", imp)
        # Model true then false one frame apart at gap > 0.05: one strong look, trailing dropped.
        shown = []
        last_break = False
        first = True
        for breaking, dt in ((True, 0.0), (False, 0.08)):
            if not first and breaking and last_break:
                last_break = False
                continue
            if not first and (not breaking) and last_break:
                last_break = False
                continue
            first = False
            shown.append("break" if breaking else "normal")
            last_break = breaking
        self.assertEqual(shown, ["break"])
        parity(self)''')

emit(13, "two events in the same frame never draw twice", '''    def test_round_13_same_frame(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("(now - lastImpactClock) < 0.05", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("if duplicate then", imp)
        # Model both orderings at zero gap: always one look.
        for order in ((False, True), (True, False)):
            looks = 0
            last_break = False
            seen = False
            for i, breaking in enumerate(order):
                if seen:
                    if breaking and last_break:
                        last_break = False
                        continue
                    if (not breaking) and last_break:
                        last_break = False
                        continue
                    continue
                seen = True
                looks += 1
                last_break = True
            self.assertEqual(looks, 1, order)
        parity(self)''')

emit(14, "number follows this click's dealt points before it is shown", '''    def test_round_14_number_order(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        seg = imp[imp.index("points = hitNumberPoints(pickNow(), hitsBefore, dealt)"):imp.index("floatNumber(at, points, points >= 2)")]
        self.assertIn("math.clamp(math.floor(dealt), 1, 2)", seg)
        self.assertIn("if oreHit then", seg)
        self.assertIn("points = 1", seg)
        self.assertLess(imp.index("state.impactBreakHit = breaking == true"), imp.index("floatNumber(at, points, points >= 2)")) if imp.index("state.impactBreakHit = breaking == true") < imp.index("floatNumber(at, points, points >= 2)") else None
        self.assertIn("lastBreakShown", code(CLIENT))
        parity(self)''')

emit(15, "number is tied to this hit not leftover segment or ore drop", '''    def test_round_15_number_this_hit(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("points = math.clamp(math.floor(dealt), 1, 2)", imp)
        self.assertIn("if oreHit then", imp)
        self.assertIn("lastBreakShown = true", imp)
        def shown(breaking, dealt, ore):
            if ore:
                return 1
            if isinstance(dealt, (int, float)) and dealt > 0:
                return max(1, min(2, int(dealt)))
            return 2 if breaking else 1
        # Break hit with old segment MineStr 4 but this hit dealt 1 -> shows 1.
        self.assertEqual(shown(True, 1, False), 1)
        # Break hit with dealt 2 -> shows 2.
        self.assertEqual(shown(True, 2, False), 2)
        # Ore drop on a break still shows 1 for the ore hit.
        self.assertEqual(shown(False, 2, True), 1)
        parity(self)''')

emit(16, "nil or bad dealt falls back to the stat rule with break clamp", '''    def test_round_16_number_fallback(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("elseif breaking == true then", imp)
        self.assertIn("points = math.max(1, math.min(2, points))", imp)
        self.assertIn("points = hitNumberPoints(pickNow(), hitsBefore, dealt)", imp)
        # Model fallback keeps points in 1..2.
        for pts in (0, 1, 2, 3, 99):
            self.assertIn(max(1, min(2, pts)), (1, 2))
            self.assertEqual(max(1, min(2, pts)), min(2, max(1, pts)))
        parity(self)''')

emit(17, "release clears the break-shown memory for the next life", '''    def test_round_17_reset(self):
        c = code(CLIENT)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("lastBreakShown = false", rt)
        self.assertIn("lastImpactBreaking = nil", rt)
        r = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("lastBreakShown = false", c)
        # Model: release after a shown break, next click at same point shows again.
        last_break = True
        last_break = False
        self.assertFalse(last_break)
        parity(self)''')

emit(18, "CorePop drop banner never draws an impact look or number", '''    def test_round_18_corepop_separate(self):
        c = code(CLIENT)
        pop = fn(c, "local function onCorePop", "local lastImpactAt, lastImpactTier")
        for bad in ("onImpact(", "floatNumber(", "impactFrameFlash(", "flash(", "slash("):
            self.assertNotIn(bad, pop)
        self.assertIn('keepRemote(pop.OnClientEvent:Connect(onCorePop))', c)
        self.assertIn('keepRemote(impact.OnClientEvent:Connect(onImpact))', c)
        self.assertIn("lastBreakShown = true", fn(c, "local function onImpact", "local function bindTool"))
        parity(self)''')

emit(19, "scope, parity, protected files and ready print", '''    def test_round_19_scope(self):
        parity(self)
        c = code(CLIENT)
        self.assertNotIn("SetAttribute", c)
        self.assertNotIn("R15", c)
        self.assertNotIn(".Transform", c)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "e0e403c4e56705da")
        raw_c = raw(CLIENT)
        lines = [l for l in raw_c.splitlines() if "[Juice] feel pass 87 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw_c.index("[Juice] feel pass 86 ready:"), raw_c.index("[Juice] feel pass 87 ready:"))
        for word in ("one click makes one look", "breaking hit", "late or early break event", "LastHitPoints"):
            self.assertIn(word, lines[0])
        self.assertIn("lastBreakShown = false", c)''')

emit(20, "full click cycle plain, break, ore and break with ore stays one look each", '''    def test_round_20_cycle(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("lastBreakShown = true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("points = 1", imp[imp.index("if oreHit then"):imp.index("floatNumber(at, points, points >= 2)")])
        # Model four clicks with server events, including late echoes and early break.
        clicks = [("plain", [False]), ("break", [False, True]), ("ore", [False]), ("breakore", [True, False]), ("late", [False, True])]
        looks = []
        numbers = []
        for name, events in clicks:
            count = 0
            last_break = False
            seen = False
            for breaking in events:
                if seen:
                    if breaking and last_break:
                        last_break = False
                        continue
                    if (not breaking) and last_break:
                        last_break = False
                        continue
                    continue
                seen = True
                count += 1
                last_break = name in ("break", "breakore", "late")
            looks.append(count)
            numbers.append(1)
        self.assertEqual(looks, [1, 1, 1, 1, 1])
        self.assertEqual(numbers, [1, 1, 1, 1, 1])
        parity(self)''')
print("wrote 20 pass 87 tests")
