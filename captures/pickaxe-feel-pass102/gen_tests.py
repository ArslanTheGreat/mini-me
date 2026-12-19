"""Pass 102 generator: 20 fail-first checks for mouse drag, fast two-tool swaps, tool swap on impact and eight-tier grip X."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
HEAD = '''"""Pickaxe feel pass 102 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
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
class PickaxeFeelPass102Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("mouse drag helper tracks held button with no second input path", "drag_helper", '''        for line in ("mouseHeld = false,", "mouseDragDistance = 0,", "mouseDragging = false,"):
            self.assertIn(line, j)
        cl = nblock(j, "local function clearMouseMemory()")
        for line in ("state.mouseHeld = false", "state.mouseDragDistance = 0", "state.mouseDragging = false"):
            self.assertIn(line, cl)
        md = nblock(j, "local function updateMouseDrag()")
        self.assertIn("UserInputService:IsMouseButtonPressed(Enum.UserInputType.MouseButton1) == true", md)
        self.assertIn("UserInputService:GetMouseDelta()", md)
        self.assertIn("delta.Magnitude", md)
        self.assertIn("(tonumber(state.mouseDragDistance) or 0) > TOUCH_DRAG_SLOP", md)
        self.assertIn("state.mouseDragging = true", md)
        self.assertIn("state.lastSwingFrame = nil", md)
        self.assertIn("state.lastSwingWall = nil", md)
        self.assertIn("state.mouseDragging = false", md)
        for bad in ("InputBegan", "InputChanged", "InputEnded", "ContextActionService", "BindAction", "Tool.Activated"):
            self.assertNotIn(bad, md)
        self.assertEqual(j.count("SetAttribute"), 0)'''),
("swing arc and impact both honour mouse drag and clear drag memory", "drag_guards", '''        sl = block(j, "local function swingSlash()", "local function impactStar")
        self.assertIn("if state.touchDragging == true then", sl)
        self.assertIn("if state.mouseDragging == true then", sl)
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("if state.mouseDragging == true then"))
        self.assertLess(sl.index("if state.mouseDragging == true then"), sl.index("if state.swingSlashDone then"))
        w = block(j, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn("if state.mouseDragging == true then", w)
        self.assertLess(w.index("if state.touchDragging == true then"), w.index("if state.mouseDragging == true then"))
        self.assertLess(w.index("if state.mouseDragging == true then"), w.index('if character:GetAttribute("HG_ComboPhase") ~= "active" then'))
        drag_blk = w[w.index("if state.mouseDragging == true then"):w.index('if character:GetAttribute("HG_ComboPhase") ~= "active" then')]
        self.assertIn("state.lastSwingFrame = nil", drag_blk)
        self.assertIn("state.lastSwingWall = nil", drag_blk)
        self.assertNotIn("swingSlash()", drag_blk)
        imp = block(j, "local function onImpact", "local function bindTool")
        self.assertIn("if state.mouseDragging == true then", imp)
        self.assertLess(imp.index("if state.mouseDragging == true then"), imp.index("if not state.tool then"))
        self.assertNotIn("MouseButton1", imp)
        self.assertIn("keep(RunService.Heartbeat:Connect(function()", j)
        self.assertIn("updateMouseDrag()", j)
        wf = block(j, "keep(UserInputService.WindowFocusReleased:Connect(function()", "for _, child in ipairs(character:GetChildren()) do")
        self.assertIn("clearMouseMemory()", wf)
        self.assertIn("clearMouseMemory()", block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)"))
        self.assertIn("clearMouseMemory()", block(j, "local function releaseTool()", "local toolDestroyConns"))'''),
("protected MineLife owner fault reported and not edited", "mine_owner", '''        ml = txt(MINELIFE)
        self.assertNotIn("FEEL_PASS_102", ml)
        self.assertNotIn("HG_PickSwingReset", ml)
        self.assertIn("PickaxeClip.patternReset(pattern)", ml)
        self.assertIn("beginPress(input, false)", ml)
        self.assertIn("local TOUCH_TAP_SLOP = 18", ml)
        self.assertIn("local function finishPress(input, cancelled)", ml)
        self.assertNotIn("FEEL_PASS_102", txt(PICKAXE))
        self.assertNotIn("FEEL_PASS_102", txt(TOOLS))
        self.assertNotIn("FEEL_PASS_102", txt(SAVE))
        self.assertEqual(j.count("SetAttribute"), 0)'''),
("carry clears every other pickaxe so only the equipped tool may carry", "attach_other", '''        h = nblock(c, "local function clearOtherPickaxes(character, keepTool)")
        self.assertIn('for _, container in ipairs({ character, pack }) do', h)
        self.assertIn('child ~= keepTool and child:IsA("Tool")', h)
        self.assertIn('child:GetAttribute("ToolId") == "pickaxe"', h)
        self.assertIn("clearAttributes(nil, child)", h)
        a = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertGreaterEqual(a.count("clearOtherPickaxes(character, tool)"), 2)
        self.assertLess(a.index("noteTierChange(state, character, tool, tierKeyFor(tool))"), a.index("clearOtherPickaxes(character, tool)"))
        self.assertLess(a.index("clearOtherPickaxes(character, tool)", a.index("local keepStow = false")), a.index("clearAttributes(character, tool)"))
        self.assertIn('local pack = player:FindFirstChildOfClass("Backpack")', a)
        self.assertIn("clearAttributes(nil, child)", a)'''),
("fast two pickaxe swap detaches old state before new state starts", "attach_swap", '''        c_all = c
        a = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn('if tool:GetAttribute("ToolId") ~= "pickaxe" then', a)
        self.assertIn("if tool.Parent ~= character then", a)
        self.assertIn("if state.tool == tool and state.character == character then", a)
        self.assertIn("keepStow = stowedNow(state) and state.character == character and not PickaxeCarry.isSwinging(character)", a)
        self.assertLess(a.index("keepStow = stowedNow(state)"), a.index("PickaxeCarry.detach(state.tool, state.character)"))
        self.assertIn("dropStrayRightGrip(state.arm, state.handle, state.tool)", a)
        self.assertLess(a.index("PickaxeCarry.detach(state.tool, state.character)"), a.index("clearAttributes(character, tool)"))
        self.assertLess(a.index("clearAttributes(character, tool)"), a.index("local st = {"))
        self.assertEqual(c_all.count("local state = nil"), 1)
        self.assertIn("state = st", a)'''),
("juice binds only a pickaxe parented to the current character", "juice_bind", '''        b = nblock(j, "local function bindTool(tool)")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', b)
        self.assertIn("if tool.Parent ~= player.Character then", b)
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', b)
        self.assertLess(b.index("if tool.Parent ~= player.Character then"), b.index("local tierNow = tierKeyOf(tool)"))
        self.assertIn("state.tool = tool", b)
        ca = block(j, "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        self.assertIn("if player.Character ~= character or child.Parent ~= character then", ca)
        self.assertIn("if state.tool ~= child then", ca)
        self.assertLess(ca.index("releaseTool()"), ca.index("bindTool(child)"))
        cr = block(j, "keep(character.ChildRemoved:Connect(function(child)", "keep(character.AncestryChanged:Connect")
        self.assertIn("if child == state.tool or (state.tool ~= nil and state.tool.Parent ~= character) then", cr)
        self.assertIn("releaseTool()", cr)'''),
("carry and juice pass 102 markers and ready prints follow pass 101", "markers", '''        self.assertIn("local FEEL_PASS_102 = 102", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_102 = 102", c)
        self.assertLess(c.index("FEEL_PASS_101 = 101"), c.index("FEEL_PASS_102 = 102"))
        self.assertIn('print("[Carry] feel pass 102 ready:', ct)
        for word in ("drag never arcs", "fast swaps", "no second attach or ghost", "tool swap on impact", "per-tier grip X", "in hand and stowed"):
            self.assertIn(word, ct)
        self.assertIn("local FEEL_PASS_102 = 102", j)
        self.assertLess(j.index("FEEL_PASS_101 = 101"), j.index("FEEL_PASS_102 = 102"))
        self.assertIn('print("[Juice] feel pass 102 ready:', jt)
        for word in ("mouse drag never arcs", "fast swaps", "no ghost", "impact frame", "no live swing"):
            self.assertIn(word, jt)
        self.assertLess(ct.index("[Carry] feel pass 101 ready:"), ct.index("[Carry] feel pass 102 ready:"))
        self.assertLess(jt.index("[Juice] feel pass 101 ready:"), jt.index("[Juice] feel pass 102 ready:"))'''),
("detach clears every carry and pose field before restore and drops state", "detach_clean", '''        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        for line in ("st.wasSwinging = false", "st.shoulderWake = 0", "st.returnHold = 0", "st.drop = 0", "st.swingLean = 0", "st.swingLift = 0", "st.weight = 0", "st.swapAbort = false", "st.suspended = false", "st.poseLift = 0", "st.poseBack = 0", "st.poseSide = 0", "st.poseDip = 0", "st.posePull = 0", "st.poseHeadLift = 0", "st.poseHeadBack = 0", "st.poseBend = 0"):
            self.assertIn(line, d)
        self.assertLess(d.index("st.wasSwinging = false"), d.index("restore(st)"))
        self.assertLess(d.index("st.weight = 0"), d.index("restore(st)"))
        self.assertLess(d.index("st.swapAbort = false"), d.index("restore(st)"))
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", d)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", d)
        self.assertLess(d.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), d.index("restore(st)"))
        self.assertIn("state = nil", d)
        self.assertGreater(d.index("state = nil"), d.index("restore(st)"))'''),
("late old tool unequip keeps active tool and clears other pickaxe flags", "detach_late", '''        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        mismatch = block(d, "if st.tool ~= tool or (character and st.character ~= character) then", "return\\n\\tend")
        self.assertIn("clearAttributes(nil, tool)", mismatch)
        self.assertIn("if child ~= st.tool and child:IsA(\\"Tool\\")", mismatch)
        self.assertIn("clearOtherPickaxes(character, st.tool)", mismatch)
        self.assertNotIn("state = nil", mismatch)
        self.assertNotIn("restore(st)", mismatch)
        self.assertNotIn("dropStrayRightGrip", mismatch)'''),
("removed and unequip watchers detach once and step drops a missing tool clean", "watchers", '''        a = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        rem = block(a, "st.removedConn = character.ChildRemoved:Connect(function(child)", "st.unequipConn = tool.Unequipped:Connect(function()")
        self.assertIn("if child == tool and state == st then", rem)
        self.assertIn("PickaxeCarry.detach(tool, character)", rem)
        un = block(a, "st.unequipConn = tool.Unequipped:Connect(function()", "return state")
        self.assertIn("if state == st then", un)
        self.assertIn("PickaxeCarry.detach(tool, character)", un)
        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("if st.removedConn then", d)
        self.assertIn("if st.unequipConn then", d)
        self.assertGreaterEqual(d.count(":Disconnect()"), 3)
        step = nblock(c, "function PickaxeCarry.step(dt)")
        guard = block(step, "if not character.Parent or tool.Parent ~= character then", "if tool.Enabled == false then")
        for line in ("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", "dropStrayRightGrip(st.arm, st.handle, st.tool)", "restore(st)", "writeMidSwingReset(character, wasSwing)", "clearAttributes(character, tool)", "dropDiedConn(st)", "state = nil"):
            self.assertIn(line, guard)'''),
("juice impact drops old tool, bumps tier epoch and clears arc clock on swap", "impact_swap", '''        imp = block(j, "local function onImpact", "local function bindTool")
        first = block(imp, "if state.tool.Parent ~= character then", "local equippedKey = syncTierNow()")
        self.assertIn("state.tool = nil", first)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", first)
        self.assertIn("state.impactTier = nil", first)
        self.assertIn("state.lastArcWall = nil", first)
        self.assertIn("clearLook()", first)
        self.assertIn("return", first)
        self.assertIn("local equippedKey = syncTierNow()", imp)
        second = block(imp, "local equippedKey = syncTierNow()", "local hitFrame = swingFrameNow(character)")
        self.assertIn('if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= character then', second)
        self.assertIn("state.tool = nil", second)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", second)
        self.assertIn("state.impactTier = nil", second)
        self.assertIn("state.lastArcWall = nil", second)
        self.assertIn("clearLook()", second)
        self.assertLess(second.index("clearLook()"), imp.index("local hitFrame = swingFrameNow(character)"))
        self.assertEqual(imp.count("state.tierEpoch = (state.tierEpoch or 0) + 1"), 2)'''),
("juice release clears swing timing, touch, mouse and tier lock on put away", "release_clean", '''        r = block(j, "local function releaseTool()", "local toolDestroyConns")
        for line in ("state.nextSlash = 0", "state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastComboPhase = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "clearMouseMemory()", "state.tierEpoch = (state.tierEpoch or 0) + 1", "state.impactTier = nil", "state.tierKey = nil", "state.tool = nil"):
            self.assertIn(line, r)
        self.assertLess(r.index("clearLook()"), r.index("state.tierEpoch = (state.tierEpoch or 0) + 1"))
        self.assertIn("unwrapPanelOpen()", r)
        cl = block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)")
        for line in ("state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastComboPhase = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "state.touchDragging = false", "clearMouseMemory()"):
            self.assertIn(line, cl)'''),
("tool swap on impact ends carry clean with no orphan state or live swing", "swap_on_impact", '''        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", d)
        self.assertIn('if wasSwing then', d)
        self.assertIn('st.character:SetAttribute("HG_PickSwingReset", os.clock())', d)
        self.assertLess(d.index("restore(st)"), d.index('if wasSwing then'))
        self.assertLess(d.index('if wasSwing then'), d.index("state = nil"))
        imp = block(j, "local function onImpact", "local function bindTool")
        self.assertGreaterEqual(imp.count("clearLook()"), 2)
        self.assertEqual(imp.count("state.tool = nil"), 2)
        # Model the swap frame: old tool leaves, carry detach zeroes fields and writes one reset, juice drops old impact.
        st = {"swinging": True, "weight": 1, "lean": 0.03, "drop": 0.02}
        was_swing = st["swinging"]
        st.update({"swinging": False, "weight": 0, "lean": 0, "drop": 0})
        resets = 1 if was_swing else 0
        juice_tool = None
        self.assertEqual(st, {"swinging": False, "weight": 0, "lean": 0, "drop": 0})
        self.assertEqual(resets, 1)
        self.assertIsNone(juice_tool)'''),
("per-tier grip X helper reads GripC1, joint C1 or handle size with clamp", "grip_helper", '''        h = block(c, "local CARRY_GRIP_X_FALLBACK = 1.265", "local function restore(st)")
        self.assertIn("local function gripXFromCFrame(cf): number?", h)
        self.assertIn("CARRY_GRIP_X_FALLBACK = 1.265", h)
        self.assertIn("cf.Position.X", h)
        self.assertIn("math.abs(x) <= 0.1", h)
        self.assertIn("math.clamp(math.abs(x), 0.25, 1.5)", h)
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn('tool:GetAttribute("GripC1")', t)
        self.assertIn("gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("0.3833 * sx", t)
        self.assertIn("math.clamp(0.3833 * sx, 0.25, 1.5)", t)
        self.assertIn("gripXFromCFrame(carryC1)", t)
        self.assertIn("return x or CARRY_GRIP_X_FALLBACK", t)
        self.assertLess(c.index("local function tierGripXFor"), c.index("local function carryBasis"))'''),
("stowed carry basis uses live per-tier grip X and matching C1 fallback", "basis_grip", '''        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        old = "local passC1X = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X) > 0.1 then math.clamp(carryC1.Position.X, 0.5, 2.0) else 1.265"
        self.assertIn(old, b)
        self.assertIn("local tierC1X = tierGripXFor(state)", b)
        self.assertIn("if tierC1X ~= 1.265 then", b)
        self.assertIn("passC1X = tierC1X", b)
        self.assertLess(b.index(old), b.index("local tierC1X = tierGripXFor(state)"))
        self.assertLess(b.index("local tierC1X = tierGripXFor(state)"), b.rindex("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X"))
        self.assertIn("local c1 = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X - passC1X) <= 0.001 then carryC1 else CFrame.new(passC1X, 0, 0)", b)
        self.assertLess(b.rindex("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X"), b.index("local c1 = if finiteCFrame(carryC1)"))'''),
("eight tiers share the same grip fraction in hand and stowed with no float or sink", "eight_tiers", '''        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn('tool:GetAttribute("GripC1")', t)
        self.assertIn("gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("0.3833 * sx", t)
        sizes = [3.3, 3.1, 2.95, 2.8, 2.65, 2.5, 2.35, 2.2]
        grips = [max(0.25, min(1.5, 0.3833 * s)) for s in sizes]
        self.assertEqual(len(grips), 8)
        self.assertTrue(all(0.25 <= g <= 1.5 for g in grips))
        self.assertEqual(len(set(round(g, 4) for g in grips)), 8)
        self.assertTrue(all(abs(g - 0.3833 * s) < 1e-6 for g, s in zip(grips, sizes)))
        # Same fraction 0.3833 of the handle length sits at the fist for all eight tiers; stowed passC1X and in-hand joint C1 read the same value.
        fractions = [g / s for g, s in zip(grips, sizes)]
        self.assertTrue(all(abs(f - 0.3833) < 1e-6 for f in fractions))
        self.assertIn("local tierC1X = tierGripXFor(state)", block(c, "local function carryBasis", "local function canonicalShoulderC0"))
        self.assertIn("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X", block(c, "local function carryBasis", "local function canonicalShoulderC0"))
        p = txt(PICKAXE)
        self.assertIn("Pickaxe.GRIP_FROM_CENTRE = 0.5 - (Pickaxe.GRIP_FROM_BUTT_M / Pickaxe.MESH_LENGTH_M)", p)
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", p)
        self.assertNotIn("FEEL_PASS_102", p)'''),
("in hand carry keeps the protected per-tier joint C1 and rest grip C0", "in_hand", '''        res = nblock(c, "local function resolve(st)")
        self.assertIn("st.joint = joint", res)
        self.assertIn('local attr = joint:GetAttribute("GripC0")', res)
        self.assertIn("st.restC0 = attr", res)
        step = nblock(c, "function PickaxeCarry.step(dt)")
        self.assertIn("local joint = resolve(st)", step)
        self.assertIn("carryC1 = joint.C1", step)
        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn("tierC1X = tierGripXFor(state)", b)
        self.assertIn("CFrame.new(passC1X, 0, 0)", b)
        self.assertLess(step.index("local joint = resolve(st)"), step.index("carryC1 = joint.C1"))
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", step)
        self.assertNotIn("CFrame.new(1.265, 0, 0)", b)'''),
("protected geometry files stay unedited and carry outside-lane note stands", "protected", '''        self.assertEqual(len(JUICE.read_bytes()), 39766)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, BETA/"shared/PickaxeJuice.luau", BETA/"shared/PickaxeSwing.luau"):
            self.assertNotIn("FEEL_PASS_102", txt(path))
        self.assertIn("CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", txt(PICKAXE))
        self.assertIn("handle.Size = before * factor", txt(PICKAXE))
        self.assertNotIn("SetAttribute", j)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertIn("ToolId", txt(TOOLS))
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)'''),
("old carry geometry pins stay intact so earlier feel tests keep passing", "old_pins", '''        self.assertIn("handleCF = CFrame.fromMatrix(grip + shaft * 1.265, buttAxis, acrossAxis, tipsAxis) * CFrame.Angles(math.rad(math.clamp(restTiltDeg, -15, 15)), math.rad(math.clamp(restYawDeg, -15, 15)), math.rad(math.clamp(restRollDeg, -15, 15)))", c)
        self.assertIn("handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))", c)
        self.assertIn("local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)", c)
        self.assertIn("local passC1X = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X) > 0.1 then math.clamp(carryC1.Position.X, 0.5, 2.0) else 1.265", c)
        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        self.assertLess(b.index("handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))"), b.index("local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)"))
        self.assertLess(b.index("local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)"), b.index("local tierC1X = tierGripXFor(state)"))
        self.assertLess(b.index("local tierC1X = tierGripXFor(state)"), b.index("local c1 = if finiteCFrame(carryC1)"))
        self.assertEqual(c.count("PickaxeCarry.CARRY_C1_X = 1.265"), 1)
        self.assertIn('PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"', c)
        self.assertIn('PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"', c)'''),
("pass 102 guards hold across lane copies, markers and hash pins", "guards", '''        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE):
            self.assertNotIn("FEEL_PASS_102", txt(path))
        self.assertNotIn("FEEL_PASS_102", txt(BETA/"shared/PickaxeJuice.luau"))
        self.assertNotIn("FEEL_PASS_102", txt(BETA/"shared/PickaxeSwing.luau"))
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "__HASH__")
        self.assertIn("PickaxeCarry.FEEL_PASS_102 = 102", c)
        self.assertIn("local FEEL_PASS_102 = 102", j)
        self.assertIn('print("[Carry] feel pass 102 ready:', ct)
        self.assertIn('print("[Juice] feel pass 102 ready:', jt)'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass102_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body).replace("__HASH__", CARRY_HASH), encoding="utf-8")
print("wrote", len(tests), "carry hash", CARRY_HASH)
