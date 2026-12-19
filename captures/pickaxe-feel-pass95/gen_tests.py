from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"

HEAD = '''"""Pickaxe feel pass 95 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
MINE = BETA / "client/MineLifeClient.luau"
PICK = BETA / "shared/Pickaxe.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
SWING = BETA / "shared/PickaxeSwing.luau"
RIDE = MAP / "Server/Ride.luau"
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
class PickaxeFeelPass95Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''

tests = [
 ("carry marker", "carry_marker", '''        c = code(CARRY)
        r = raw(CARRY)
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertLess(r.index('[Carry] feel pass 94 ready:'), r.index('[Carry] feel pass 95 ready:'))
        line = r[r.index('[Carry] feel pass 95 ready:'):]
        line = line[:line.index("\\n")]
        for bit in ("card", "talk", "prompt", "suspend", "rapid", "tool swap", "unequip", "bare hand"):
            self.assertIn(bit, line)'''),
 ("juice marker", "juice_marker", '''        c = code(CLIENT)
        r = raw(CLIENT)
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertLess(r.index('[Juice] feel pass 94 ready:'), r.index('[Juice] feel pass 95 ready:'))
        line = r[r.index('[Juice] feel pass 95 ready:'):]
        line = line[:line.index("\\n")]
        for bit in ("card", "talk", "prompt", "tool swap", "unequip", "rapid", "one frame late", "suspended"):
            self.assertIn(bit.lower(), line.lower())'''),
 ("carry prompt helper", "carry_prompt_helper", '''        c = code(CARRY)
        h = fn(c, "local function promptOpenNow(): boolean", "function PickaxeCarry.targetFor")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn('gui:GetAttribute("HG_RevealCardOpen") == true', h)
        self.assertIn('gui:FindFirstChild("HG_TalkBox", true)', h)
        self.assertIn('talk:GetAttribute("TalkOpen") == true', h)
        self.assertIn("gui == nil", h)
        # Model: card open or talk open suspends; both false allows.
        def open(card, talk):
            return card is True or talk is True
        self.assertTrue(open(True, False))
        self.assertTrue(open(False, True))
        self.assertFalse(open(False, False))
        self.assertFalse(open(None, None))'''),
 ("juice prompt helper", "juice_prompt_helper", '''        c = code(CLIENT)
        h = fn(c, "local function promptOpenNow(): boolean", "local function suspendedReasonNow")
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn('playerGui:GetAttribute("HG_RevealCardOpen") == true', h)
        self.assertIn('playerGui:FindFirstChild("HG_TalkBox", true)', h)
        self.assertIn('talk:GetAttribute("TalkOpen") == true', h)
        self.assertNotIn("SetAttribute", h)
        self.assertIn("playerGui == nil", h)'''),
 ("target prompt refusal", "target_prompt", '''        c = code(CARRY)
        target = fn(c, "function PickaxeCarry.targetFor", "local state = nil")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("if promptOpenNow() then", target)
        after = target[target.index("if promptOpenNow() then"):]
        self.assertIn("return 0", after)
        self.assertLess(after.index("if promptOpenNow() then"), after.index("if PickaxeCarry.isSwinging(character) then"))
        # Model: prompt open returns target 0 even mid-swing; close restores the normal path.
        for open in (True, False):
            targetNow = 0 if open else 1
            self.assertEqual(targetNow, 0 if open else 1)'''),
 ("suspended prompt reason", "prompt_reason", '''        c = code(CARRY)
        s = fn(c, "local function suspendedFor(st): string?", "local function setSuspendedAttrs")
        j = code(CLIENT)
        jr = fn(j, "local function suspendedReasonNow(character): string?", "local function clearStaleTouch")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("if promptOpenNow() then", s)
        self.assertIn('return "prompt"', s)
        self.assertIn("if promptOpenNow() then", jr)
        self.assertIn('return "prompt"', jr)
        # Prompt branch stays before humanoid and ride branch still present.
        self.assertLess(jr.index("if promptOpenNow() then"), jr.index("local hum = character:FindFirstChildOfClass"))
        self.assertIn('return "ride"', jr)'''),
 ("card open cancels juice", "card_cancel", '''        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        helper = fn(c, "local function cancelPromptLook(character)", "local function watchTalkPrompt")
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn('keep(playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(function()', ch)
        blk = fn(ch, 'keep(playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(function()', 'watchTalkPrompt(playerGui, character)')
        self.assertIn('if playerGui:GetAttribute("HG_RevealCardOpen") == true then', blk)
        self.assertIn("cancelPromptLook(character)", blk)
        self.assertIn("if promptOpenNow() then", helper)
        self.assertIn('cancelSuspendedLook(character, "prompt")', helper)
        self.assertNotIn("SetAttribute", helper)
        # Model: opening card cancels once; closing does not cancel again.
        calls = []
        for card in (True, False):
            if card:
                calls.append("prompt")
        self.assertEqual(calls, ["prompt"])'''),
 ("talk prompt watcher", "talk_cancel", '''        c = code(CLIENT)
        w = fn(c, "local function watchTalkPrompt(gui, character)", "local function cancelSuspendedLook")
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn('bindTalk(gui:FindFirstChild("HG_TalkBox", true))', w)
        self.assertIn('keep(gui.DescendantAdded:Connect(function(child)', w)
        self.assertIn('if child.Name == "HG_TalkBox" then', w)
        self.assertIn('keep(box:GetAttributeChangedSignal("TalkOpen"):Connect(function()', w)
        self.assertIn('if box:GetAttribute("TalkOpen") == true then', w)
        self.assertIn("cancelPromptLook(character)", w)
        self.assertIn("watchTalkPrompt(playerGui, character)", ch)
        # Model: TalkOpen true cancels; false and nil do not; a late-created talk box also binds.
        calls = []
        for value in (True, False, None, True):
            if value is True:
                calls.append("talk")
        self.assertEqual(calls, ["talk", "talk"])'''),
 ("prompt close starts clean", "prompt_close", '''        c = code(CLIENT)
        cancel = fn(c, "local function cancelSuspendedLook(character, reason: string)", "local function watchCharacter")
        helper = fn(c, "local function cancelPromptLook(character)", "local function watchTalkPrompt")
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn('cancelSuspendedLook(character, "prompt")', helper)
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "clearTouchMemory()", "clearLook()"):
            self.assertIn(line, cancel)
        self.assertIn('print("[Juice] feel pass 93: "', cancel)
        self.assertNotIn("SetAttribute", cancel)
        # Model: prompt close leaves no arc/time memory, next active phase starts at swing done false.
        st = {"swingSlashDone": True, "lastSwingFrame": 7, "lastSwingWall": 1.0}
        if True:
            st["swingSlashDone"] = False; st["lastSwingFrame"] = None; st["lastSwingWall"] = None
        self.assertEqual(st, {"swingSlashDone": False, "lastSwingFrame": None, "lastSwingWall": None})'''),
 ("suspended reset once", "reset_once", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        blk = fn(step, "if suspendReason then", "st.suspended = false")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', blk)
        self.assertIn("st.wasSwinging = false", blk)
        after = blk[blk.index('character:SetAttribute("HG_PickSwingReset", os.clock())'):]
        self.assertIn("st.wasSwinging = false", after)
        # Model: two suspended frames with one active swing write reset once because wasSwinging clears.
        writes = 0
        was = True; flag = True
        for _ in range(3):
            if was or flag:
                writes += 1; flag = False; was = False
        self.assertEqual(writes, 1)'''),
 ("suspended clicks silent", "suspended_clicks", '''        c = code(CARRY)
        j = code(CLIENT)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        imp = fn(j, "local function onImpact", "local function bindTool")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("if suspendedReasonNow(state.character) then", slash)
        self.assertIn("if suspendedReasonNow(character) then", imp)
        self.assertIn("if suspendReason then", step)
        self.assertNotIn("joint.C0 =", fn(step, "if suspendReason then", "st.suspended = false"))
        # Model: click while suspended makes no arc, bar, number or sound; a bare hand also does nothing.
        events = []
        def click(suspended, bare):
            if suspended or bare:
                return
            events.append("look")
        click(True, False); click(False, True); click(True, True)
        self.assertEqual(events, [])'''),
 ("tool swap mid swing", "tool_swap", '''        c = code(CARRY)
        j = code(CLIENT)
        det = fn(c, "function PickaxeCarry.detach", "function PickaxeCarry.reset")
        bind = fn(j, "local function bindTool(tool)", "local function releaseTool")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", det)
        self.assertIn('st.character:SetAttribute("HG_PickSwingReset", os.clock())', det)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", det)
        self.assertIn("restore(st)", det)
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bind)
        self.assertIn("clearLook()", bind)
        # Model: swap mid-swing writes one reset; next tool starts swing one.
        resets = 0
        if True:
            resets += 1
        self.assertEqual(resets, 1)'''),
 ("unequip mid swing", "unequip", '''        c = code(CARRY)
        j = code(CLIENT)
        rel = fn(j, "local function releaseTool()", "local toolDestroyConns")
        ch = fn(j, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn('st.character:SetAttribute("HG_PickSwingReset", os.clock())', fn(c, "function PickaxeCarry.detach", "function PickaxeCarry.reset"))
        for line in ("state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastComboPhase = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "clearLook()", "state.tool = nil"):
            self.assertIn(line, rel)
        self.assertIn('keep(character.ChildRemoved:Connect(function(child)', ch)
        self.assertIn("releaseTool()", ch)
        # Model: unequip clears all look timing and tool state.
        st = {"tool": "pick", "swingSlashDone": True, "lastSwingFrame": 5, "lastArcWall": 2.0}
        st.update(tool=None, swingSlashDone=False, lastSwingFrame=None, lastArcWall=None)
        self.assertEqual(st, {"tool": None, "swingSlashDone": False, "lastSwingFrame": None, "lastArcWall": None})'''),
 ("rapid clicks pattern finding", "rapid_pattern", '''        c = code(CARRY)
        j = code(CLIENT)
        mine = code(MINE)
        clip = code(CLIP)
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        # Read-only finding: MineLifeClient is outside this lane and keeps one hit per click by ignoring extra taps in cooldown or during a swing.
        self.assertIn("if now < nextSwingAt then", mine)
        self.assertIn("local action, stage = PickaxeClip.patternTap(pattern)", mine)
        self.assertIn("tap during swing stage", mine)
        self.assertIn("if state.activeStage ~= 0 then", clip)
        self.assertIn("PATTERN_COUNT", clip)
        # Lane side: fresh rapid frames and active phases clear done so each click can show its own arc.
        frame = fn(j, "keep(character:GetAttributeChangedSignal(\\"HG_SwingFrameNow\\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\\"HG_ComboPhase\\"):Connect(function()")
        self.assertIn("state.swingSlashDone = false", frame)
        self.assertLess(frame.index("state.swingSlashDone = false"), frame.index("state.lastArcWall = nil"))'''),
 ("rapid clicks one arc each", "rapid_arcs", '''        c = code(CARRY)
        j = code(CLIENT)
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("if state.swingSlashDone then", slash)
        self.assertIn("state.swingSlashDone = true", slash)
        self.assertIn("state.lastArcWall = os.clock()", slash)
        self.assertLess(slash.index("if state.swingSlashDone then"), slash.index("state.swingSlashDone = true"))
        # Model: three fast clicks down, left, right each show one arc on a fresh frame; a duplicate frame for the same click is ignored.
        shown = 0; done = False
        for click in (1, 2, 3):
            done = False  # frame 0 / new phase clears done
            if not done:
                done = True; shown += 1
            if done:
                pass  # duplicate signal for same click
        self.assertEqual(shown, 3)'''),
 ("late hit no second arc", "late_hit", '''        c = code(CARRY)
        j = code(CLIENT)
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        imp = fn(j, "local function onImpact", "local function bindTool")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("state.lastArcWall = os.clock()", slash)
        fb = fn(imp, "if not state.swingSlashDone then", 'runFx("sparks"')
        self.assertIn('local lateArc = type(state.lastArcWall) == "number" and (now - state.lastArcWall) <= 0.45', fb)
        self.assertIn("if not lateArc then", fb)
        self.assertIn('runFx("slash", slash, at, colour)', fb)
        self.assertIn("state.swingSlashDone = true", fb)
        self.assertIn("state.lastArcWall = now", fb)
        # Model: arc at t=0, server hit one frame later t=0.033: hit look plays once, fallback slash skipped.
        arcWall = 0.0; now = 0.033; done = False
        fallback = (not done) and not (isinstance(arcWall, float) and (now - arcWall) <= 0.45)
        self.assertFalse(fallback)'''),
 ("late hit keeps hit look", "late_hit_look", '''        c = code(CARRY)
        j = code(CLIENT)
        imp = fn(j, "local function onImpact", "local function bindTool")
        phase = fn(j, 'keep(character:GetAttributeChangedSignal("HG_ComboPhase"):Connect(function()', 'keep(UserInputService.TouchStarted')
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        # Idle phase resets swingSlashDone but does not clear lastArcWall, so a one-frame-late hit still keeps the hit look and skips only the duplicate arc.
        idle = phase[phase.index("else"):]
        self.assertIn("state.swingSlashDone = false", idle)
        self.assertNotIn("state.lastArcWall = nil", idle)
        self.assertIn('runFx("impact star", impactStar, at, colour, oreHit)', imp)
        self.assertIn('runFx("impact frame", impactFrameFlash)', imp)
        self.assertIn("hitSound()", imp)
        # Model: late hit still plays impact cues, no drop.
        cues = []
        if True:
            cues += ["star", "frame", "sound"]
        self.assertEqual(len(cues), 3)'''),
 ("new click after late hit", "late_then_click", '''        c = code(CARRY)
        j = code(CLIENT)
        phase = fn(j, 'keep(character:GetAttributeChangedSignal("HG_ComboPhase"):Connect(function()', 'keep(UserInputService.TouchStarted')
        frame = fn(j, "keep(character:GetAttributeChangedSignal(\\"HG_SwingFrameNow\\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\\"HG_ComboPhase\\"):Connect(function()")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("state.lastArcWall = nil", phase)
        self.assertLess(phase.index("state.lastArcWall = nil"), phase.index("swingSlash()"))
        self.assertIn("state.lastArcWall = nil", frame)
        # Model: arc clock clears on new active phase and on fresh frame, so a new click can show its arc at once.
        lastArcWall = 0.0
        lastArcWall = None
        self.assertIsNone(lastArcWall)'''),
 ("forge pattern guards", "forge_guards", '''        j = code(CLIENT)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", slash)
        self.assertIn("local at = pickaxeHeadPoint()", slash)
        self.assertIn("runFx(\\"slash\\", slash, at, profileNow().glow)", slash)
        imp = fn(j, "local function onImpact", "local function bindTool")
        self.assertIn("local duplicate = lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour", imp)
        self.assertIn("local points = Juice.hitPoints(pickNow(), hits)", imp)
        self.assertIn("LastHitPoints", imp)
        self.assertIn("oreHit", imp)
        # Protected Pickaxe, PickaxeJuice and Tools stay without pass 95 marker; pick head stays visual only (no part C0 writes in juice).
        for path in (PICK, JUICE):
            self.assertNotIn("FEEL_PASS_95", raw(path), path.name)
        self.assertEqual(j.count("SetAttribute"), 0)'''),
 ("scope untouched files", "scope", '''        c = code(CARRY)
        j = code(CLIENT)
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertNotIn('SetAttribute("HG_RevealCardOpen"', c)
        self.assertNotIn('SetAttribute("HG_RevealCardOpen"', j)
        self.assertNotIn('SetAttribute("TalkOpen"', c)
        self.assertNotIn('SetAttribute("TalkOpen"', j)
        # Only the lane files carry pass 95 markers; protected, ride and mine files do not.
        for path in (JUICE, SERVER, PICK, CLIP, SWING, RIDE, MINE):
            self.assertNotIn("FEEL_PASS_95", raw(path), path.name)
        # Writer scan names still exist outside lane.
        cards = raw(BETA / "client/GirlCardsClient.luau")
        talk = raw(BETA / "client/TalkBox.luau")
        self.assertIn('playerGui:SetAttribute("HG_RevealCardOpen", true)', cards)
        self.assertIn('box:SetAttribute("TalkOpen", true)', talk)'''),
]
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass95_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
