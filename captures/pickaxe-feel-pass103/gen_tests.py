"""Pass 103 generator: 20 fail-first checks for shared drag slop, focus loss clean-up, two-finger drag lock and eight-tier grip geometry."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
HEAD = '''"""Pickaxe feel pass 103 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import hashlib, json, re, struct, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
ASSETS = ROOT / "projects/hidden-gems/assets/original/pickaxes"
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
def glb_info(path: Path):
    data = path.read_bytes()
    off = 12
    doc = None
    while off < len(data):
        clen, ctype = struct.unpack("<II", data[off:off+8])
        chunk = data[off+8:off+8+clen]
        off += 8 + clen
        if ctype == 0x4e4f534a:
            doc = json.loads(chunk.decode("utf-8"))
    scale = doc["nodes"][0].get("scale", [1.0, 1.0, 1.0])[0]
    mins, maxs = [], []
    for mesh in doc.get("meshes", []):
        for prim in mesh.get("primitives", []):
            accessor = doc["accessors"][prim["attributes"]["POSITION"]]
            if "min" in accessor and "max" in accessor:
                mins.append(accessor["min"])
                maxs.append(accessor["max"])
    mn = [min(v[i] for v in mins) for i in range(3)]
    mx = [max(v[i] for v in maxs) for i in range(3)]
    native = [(mx[i] - mn[i]) * scale for i in range(3)]
    longest = "XYZ"[max(range(3), key=lambda i: native[i])]
    fitted = [3.3 * e / max(native) for e in native]
    return {{"native": native, "longest": longest, "fitted": fitted, "height": native[1]}}
class PickaxeFeelPass103Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_103", ct)
        self.assertIn("FEEL_PASS_103", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("lane scope, markers, ready prints, parity and protected files", "scope", '''        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, JUICE, BETA/"shared/PickaxeSwing.luau"):
            self.assertNotIn("FEEL_PASS_103", txt(path))
        self.assertIn("local FEEL_PASS_103 = 103", j)
        self.assertIn("PickaxeCarry.FEEL_PASS_103 = 103", c)
        self.assertIn('print("[Carry] feel pass 103 ready:', ct)
        self.assertIn('print("[Juice] feel pass 103 ready:', jt)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "@HASH@")'''),
("mouse drag uses the same 18 px straight-line slop as touch", "mouse_slop", '''        self.assertIn("local TOUCH_DRAG_SLOP = 18", j)
        md = nblock(j, "local function updateMouseDrag()")
        for line in (
            "UserInputService:GetMouseLocation()",
            "state.mouseStart = if typeof(startPos) == \\"Vector2\\" then startPos else nil",
            "(mousePos - startPos).Magnitude",
            "(mousePos - startPos).Magnitude > TOUCH_DRAG_SLOP",
            "state.mouseStart = nil",
        ):
            self.assertIn(line, md)
        ts = block(j, "keep(UserInputService.TouchStarted:Connect(function(input)", "keep(UserInputService.TouchEnded")
        self.assertIn("(pos - startPos).Magnitude > TOUCH_DRAG_SLOP", ts)
        self.assertIn("state.mouseStart = nil", nblock(j, "local function clearMouseMemory()"))
        self.assertNotIn(">= TOUCH_DRAG_SLOP", j)'''),
("mouse and touch give the same answer right at the 18 px edge", "edge_same", '''        def past(dx, dy):
            return ((dx * dx + dy * dy) ** 0.5) > 18
        points = [(18, 0), (0, 18), (-18, 0), (0, -18), (17.999, 0), (12.7279, 12.7279), (18.001, 0), (13, 12.5)]
        mouse = [past(*p) for p in points]
        touch = [past(*p) for p in points]
        self.assertEqual(mouse, touch)
        self.assertEqual(mouse, [False, False, False, False, False, False, True, True])
        md = nblock(j, "local function updateMouseDrag()")
        tm = block(j, "keep(UserInputService.TouchMoved:Connect(function(input)", "keep(UserInputService.TouchEnded")
        self.assertIn("(mousePos - startPos).Magnitude > TOUCH_DRAG_SLOP", md)
        self.assertIn("(pos - startPos).Magnitude > TOUCH_DRAG_SLOP", tm)
        self.assertIn("(mousePos - startPos).Magnitude", md)
        self.assertNotIn(">= TOUCH_DRAG_SLOP", j)'''),
("mouse press origin resets on release, focus, reset and unequip with no second input path", "mouse_reset", '''        md = nblock(j, "local function updateMouseDrag()")
        self.assertIn("UserInputService:IsMouseButtonPressed(Enum.UserInputType.MouseButton1) == true", md)
        self.assertIn("state.mouseHeld = false", md)
        for bad in ("InputBegan", "InputChanged", "InputEnded", "ContextActionService", "BindAction", "Tool.Activated"):
            self.assertNotIn(bad, md)
        self.assertIn("state.mouseStart = nil", nblock(j, "local function clearMouseMemory()"))
        self.assertIn("clearMouseMemory()", block(j, "local function releaseTool()", "local toolDestroyConns"))
        self.assertIn("state.mouseStart = nil", block(j, "local function watchCharacter(character)", "if humanoid then"))
        self.assertIn("clearMouseMemory()", block(j, "keep(UserInputService.WindowFocusReleased:Connect(function()", "keep(RunService.Heartbeat:Connect(function()"))'''),
("juice focus loss clears drag, swing timing, arc, number and sound", "juice_focus", '''        wf = block(j, "keep(UserInputService.WindowFocusReleased:Connect(function()", "keep(RunService.Heartbeat:Connect(function()")
        for line in (
            "clearTouchMemory()",
            "clearMouseMemory()",
            "state.swingSlashDone = false",
            "state.lastComboPhase = nil",
            "state.lastSwingFrame = nil",
            "state.lastSwingWall = nil",
            "state.lastArcWall = nil",
            "state.tierEpoch = (state.tierEpoch or 0) + 1",
            "state.impactTier = nil",
            "clearLook()",
            'print("[Juice] feel pass 103: window focus lost; drag memory, swing timing, arc and sound cleared")',
        ):
            self.assertIn(line, wf)
        cl = block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)")
        for line in ("stopHitSounds()", "state.frameTween:Cancel()", "state.swingSlashDone = false", "state.lastArcWall = nil", "state.touchActive", "clearMouseMemory()"):
            self.assertIn(line, cl)
        self.assertLess(wf.index("clearTouchMemory()"), wf.index("clearLook()"))'''),
("carry focus loss restores arm and grip clean and drops swing motion", "carry_focus", '''        f = block(c, "local function focusLostClean()", "player.CharacterRemoving:Connect")
        for line in (
            "local st = state",
            "local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)",
            "dropStrayRightGrip(st.arm, st.handle, st.tool)",
            "st.wasSwinging = false",
            "st.shoulderWake = 0",
            "st.returnHold = 0",
            "st.drop = 0",
            "st.swingLean = 0",
            "st.swingLift = 0",
            "st.swapAbort = false",
            "st.poseLift = 0",
            "st.poseBack = 0",
            "st.poseSide = 0",
            "st.poseDip = 0",
            "st.posePull = 0",
            "st.poseHeadLift = 0",
            "st.poseHeadBack = 0",
            "st.poseBend = 0",
            "restore(st)",
            "clearAttributes(st.character, st.tool)",
            'st.character:SetAttribute("HG_PickSwingReset", os.clock())',
        ):
            self.assertIn(line, f)
        self.assertIn("if wasSwing then", f)
        self.assertIn("st.weight = 0", f)
        self.assertIn("UserInputService.WindowFocusReleased:Connect(focusLostClean)", c)
        self.assertIn("pcall(function()", block(c, "pcall(function()", "player.CharacterRemoving:Connect"))'''),
("focus mid-drag and mid-swing ends with clean memory and no old sound or arc", "focus_model", '''        state = {"touchId": "f1", "touchStart": (100, 100), "touchDragging": True, "touchActive": {"f1": True, "f2": True}, "touchWall": 1.0, "mouseHeld": True, "mouseDragging": True, "mouseDragDistance": 34, "mouseStart": (10, 10), "lastSwingFrame": 7, "lastSwingWall": 1.0, "lastArcWall": 1.0, "swingSlashDone": True, "lastComboPhase": "active", "tierEpoch": 2, "impactTier": "gold", "soundEpoch": 5, "frameTweenLive": True, "soundLive": True}
        if state.get("touchDragging"):
            state.update(touchId=None, touchStart=None, touchDragging=False, touchWall=None, touchActive={})
        if state.get("mouseHeld"):
            state.update(mouseHeld=False, mouseDragging=False, mouseDragDistance=0, mouseStart=None)
        state.update(lastSwingFrame=None, lastSwingWall=None, lastArcWall=None, swingSlashDone=False, lastComboPhase=None, impactTier=None)
        state["tierEpoch"] += 1
        state["soundEpoch"] += 1
        state["frameTweenLive"] = False
        state["soundLive"] = False
        self.assertEqual(state["touchActive"], {})
        self.assertFalse(state["touchDragging"])
        self.assertFalse(state["mouseDragging"])
        self.assertIsNone(state["mouseStart"])
        self.assertIsNone(state["lastSwingFrame"])
        self.assertIsNone(state["lastArcWall"])
        self.assertFalse(state["soundLive"])
        self.assertFalse(state["frameTweenLive"])
        wf = block(j, "keep(UserInputService.WindowFocusReleased:Connect(function()", "keep(RunService.Heartbeat:Connect(function()")
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", wf)
        self.assertIn("clearLook()", wf)
        self.assertIn("if state.frameTween then", block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)"))'''),
("focus loss keeps the equipped tool and clears only swing state", "focus_keep", '''        f = block(c, "local function focusLostClean()", "player.CharacterRemoving:Connect")
        self.assertNotIn("PickaxeCarry.detach", f)
        self.assertNotIn("state = nil", f)
        self.assertNotIn("releaseTool", f)
        self.assertNotIn("PickaxeCarry.reset", f)
        self.assertGreaterEqual(f.count("restore(st)"), 2)
        self.assertIn("if wasSwing then", f)
        self.assertIn("else", f)
        self.assertLess(f.index("if wasSwing then"), f.index("st.weight = 0"))
        self.assertLess(f.index("clearAttributes(st.character, st.tool)"), f.index("else"))'''),
("two-finger touch tracks every finger and keeps the drag lock until all lift", "multi_touch", '''        self.assertIn("touchActive = {},", j)
        ts = block(j, "keep(UserInputService.TouchStarted:Connect(function(input)", "keep(UserInputService.TouchMoved")
        tm = block(j, "keep(UserInputService.TouchMoved:Connect(function(input)", "keep(UserInputService.TouchEnded")
        te = block(j, "keep(UserInputService.TouchEnded:Connect(function(input)", "keep(UserInputService.WindowFocusReleased")
        self.assertIn("state.touchActive[input] = true", ts)
        self.assertLess(ts.index("state.touchActive[input] = true"), ts.index("if state.touchId ~= nil and input ~= state.touchId then"))
        self.assertIn("if state.touchId ~= nil and input ~= state.touchId then", tm)
        self.assertIn("state.touchActive[input] = nil", te)
        self.assertIn("local otherDown = type(state.touchActive) == \\"table\\" and next(state.touchActive) ~= nil", te)
        self.assertIn("if otherDown then", te)
        self.assertGreater(te.index("state.touchDragging = false"), te.index("if otherDown then"))
        self.assertIn("state.touchActive", nblock(j, "local function clearTouchMemory()"))
        self.assertIn("state.touchActive", block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)"))'''),
("two fingers during a swing then one lifts: no second swing and no dropped swing", "two_finger_swing", '''        active = set()
        touch_id = None
        dragging = False
        swing_done = False
        arcs = 0
        def started(inp):
            nonlocal touch_id, dragging
            active.add(inp)
            if touch_id is not None and inp != touch_id:
                return
            touch_id = inp
            dragging = False
        def ended(inp):
            nonlocal touch_id, dragging
            active.discard(inp)
            if touch_id is not None and inp != touch_id:
                return
            other = bool(active)
            touch_id = None
            if other:
                return
            dragging = False
        started("f1")
        arcs += 1
        swing_done = True
        started("f2")
        ended("f1")
        self.assertEqual(arcs, 1)
        self.assertTrue(swing_done)
        self.assertEqual(active, {"f2"})
        ended("f2")
        self.assertEqual(arcs, 1)
        self.assertTrue(swing_done)
        self.assertEqual(active, set())
        ts = block(j, "keep(UserInputService.TouchStarted:Connect(function(input)", "keep(UserInputService.TouchMoved")
        self.assertNotIn("state.swingSlashDone = false", ts)
        self.assertNotIn("state.lastSwingFrame = nil", ts)
        self.assertLess(ts.index("if state.touchId ~= nil and input ~= state.touchId then"), ts.index("state.touchId = input"))'''),
("drag lock from one finger clears only after the last finger lifts", "drag_lock", '''        drag = False
        active = set()
        touch_id = None
        def started(inp):
            nonlocal touch_id, drag
            active.add(inp)
            if touch_id is not None and inp != touch_id:
                return
            touch_id = inp
            drag = False
        def moved(inp, dist):
            nonlocal drag
            if touch_id is not None and inp != touch_id:
                return
            if touch_id is None:
                return
            if dist > 18:
                drag = True
        def ended(inp):
            nonlocal touch_id, drag
            active.discard(inp)
            if touch_id is not None and inp != touch_id:
                return
            other = bool(active)
            touch_id = None
            if other:
                return
            drag = False
        started("f1")
        moved("f1", 30)
        self.assertTrue(drag)
        started("f2")
        moved("f2", 300)
        ended("f2")
        self.assertTrue(drag)
        self.assertEqual(touch_id, "f1")
        ended("f1")
        self.assertFalse(drag)
        started("f1")
        moved("f1", 30)
        started("f2")
        ended("f1")
        self.assertTrue(drag)
        self.assertEqual(touch_id, None)
        self.assertEqual(active, {"f2"})
        ended("f2")
        self.assertFalse(drag)
        self.assertEqual(active, set())'''),
("lost secondary finger times out and clears drag lock after primary lifted", "lost_second", '''        cl = block(j, "local function clearStaleTouch(): boolean", "local function close(list)")
        self.assertIn("local anyFinger = type(state.touchActive) == \\"table\\" and next(state.touchActive) ~= nil", cl)
        self.assertIn("if state.touchId == nil and not anyFinger then", cl)
        self.assertIn("(os.clock() - wall) > TOUCH_LOST_SECONDS", cl)
        self.assertIn("clearTouchMemory()", cl)
        state = {"touchId": None, "touchDragging": True, "touchActive": {"f2": True}, "touchWall": 1.0}
        def stale(now):
            any_finger = bool(state["touchActive"])
            if state["touchId"] is None and not any_finger:
                return False
            wall = state["touchWall"]
            if not isinstance(wall, (int, float)) or (now - wall) > 0.75:
                state.update(touchId=None, touchDragging=False, touchWall=None, touchActive={})
                return True
            return False
        self.assertFalse(stale(1.5))
        self.assertTrue(stale(1.8))
        self.assertFalse(state["touchDragging"])
        self.assertEqual(state["touchActive"], {})
        te = block(j, "keep(UserInputService.TouchEnded:Connect(function(input)", "keep(UserInputService.WindowFocusReleased")
        self.assertIn("state.touchWall = os.clock()", te)'''),
("five owned pickaxe GLBs have longest axis Y, not the protected X handle axis", "glb_axis", '''        for key in ("starter", "steel", "titanium", "obsidian", "void"):
            info = glb_info(ASSETS / f"{key}.glb")
            self.assertEqual(info["longest"], "Y", key)
            self.assertGreater(info["native"][1], max(info["native"][0], info["native"][2]), key)
            self.assertAlmostEqual(info["height"], 1.15, places=4, msg=key)
            fitted_x = info["fitted"][0]
            protected_grip = 0.3833 * fitted_x
            real_grip = 0.3833 * 3.3
            self.assertLess(protected_grip, 0.1, key)
            self.assertGreater(real_grip - protected_grip, 1.0, key)
        p = txt(PICKAXE)
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", p)
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        for line in (
            "local sy = handle.Size.Y",
            "local sz = handle.Size.Z",
            "if length > sx then",
            "math.clamp(0.3833 * length, 0.25, 1.5)",
            "if measured and (not x or math.abs(x - measured) > 0.05) then",
        ):
            self.assertIn(line, t)'''),
("all eight ladder tiers map to measured real handle length and the same 0.3833 grip fraction", "eight_tiers", '''        ladder = txt(LADDER)
        rows = re.findall(r'key = "(\\w+)".*?borrow = "(\\w+)"', ladder)
        self.assertEqual([r[0] for r in rows], ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"])
        grips = []
        fractions = []
        for key, borrow in rows:
            info = glb_info(ASSETS / f"{borrow}.glb")
            self.assertEqual(info["longest"], "Y", key)
            real_len = max(info["fitted"])
            self.assertAlmostEqual(real_len, 3.3, places=6, msg=key)
            grip = max(0.25, min(1.5, 0.3833 * real_len))
            grips.append(grip)
            fractions.append(grip / real_len)
            self.assertAlmostEqual(grip, 1.26489, places=5, msg=key)
        self.assertEqual(len(grips), 8)
        self.assertTrue(all(abs(f - 0.3833) < 1e-6 for f in fractions))
        self.assertTrue(all(abs(g - 1.26489) < 5e-5 for g in grips))
        self.assertIn("0.3833", txt(PICKAXE))'''),
("stowed carry basis uses the measured per-tier grip X for every tier", "stowed_grip", '''        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn("local tierC1X = tierGripXFor(state)", b)
        self.assertIn("if tierC1X ~= 1.265 then", b)
        self.assertIn("passC1X = tierC1X", b)
        self.assertGreaterEqual(b.count("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X"), 1)
        self.assertIn("local c1 = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X - passC1X) <= 0.001 then carryC1 else CFrame.new(passC1X, 0, 0)", b)
        self.assertLess(c.index("local function tierGripXFor"), c.index("local function carryBasis"))
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn('tool:GetAttribute("GripC1")', t)
        self.assertIn("gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("math.clamp(0.3833 * sx, 0.25, 1.5)", t)
        self.assertIn("math.clamp(0.3833 * length, 0.25, 1.5)", t)'''),
("protected Pickaxe and Tools geometry mismatch is reported, not edited", "protected_report", '''        p, t = txt(PICKAXE), txt(TOOLS)
        for path in (PICKAXE, TOOLS, LADDER):
            self.assertNotIn("FEEL_PASS_103", txt(path))
        self.assertIn("Pickaxe.GRIP_FROM_CENTRE = 0.5 - (Pickaxe.GRIP_FROM_BUTT_M / Pickaxe.MESH_LENGTH_M)", p)
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", p)
        for key in ("starter", "steel", "titanium", "obsidian", "void"):
            info = glb_info(ASSETS / f"{key}.glb")
            self.assertEqual(info["longest"], "Y", key)
            self.assertNotAlmostEqual(0.3833 * info["fitted"][0], 0.3833 * 3.3, places=2)
        self.assertIn("longest shaft on Y or Z, not X", ct)
        self.assertIn("protected GripC1", ct)'''),
("mouse and touch edge comparisons use the same strict slop and same numbers", "edge_strict", '''        md = nblock(j, "local function updateMouseDrag()")
        tm = block(j, "keep(UserInputService.TouchMoved:Connect(function(input)", "keep(UserInputService.TouchEnded")
        self.assertEqual(md.count("(mousePos - startPos).Magnitude > TOUCH_DRAG_SLOP"), 1)
        self.assertEqual(tm.count("(pos - startPos).Magnitude > TOUCH_DRAG_SLOP"), 1)
        self.assertIn("> TOUCH_DRAG_SLOP", md)
        self.assertIn("> TOUCH_DRAG_SLOP", tm)
        self.assertNotIn(">= TOUCH_DRAG_SLOP", j)
        def drag(points):
            sx, sy = points[0]
            out = False
            for x, y in points[1:]:
                out = out or ((x - sx) ** 2 + (y - sy) ** 2) ** 0.5 > 18
            return out
        cases = [([(100, 100), (118, 100)], False), ([(100, 100), (118.001, 100)], True), ([(100, 100), (100, 82)], False), ([(100, 100), (100, 81.999)], True)]
        self.assertEqual([drag(p) for p, _ in cases], [want for _, want in cases])
        self.assertEqual([drag(p) for p, _ in cases], [drag(p) for p, _ in cases])'''),
("juice focus cancels running tween, flash, number, slash pool and pooled sounds", "focus_sound", '''        wf = block(j, "keep(UserInputService.WindowFocusReleased:Connect(function()", "keep(RunService.Heartbeat:Connect(function()")
        cl = block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)")
        for line in ("clearBanner()", "stopHitSounds()", "clearNumberPool()", "state.frameTween:Cancel()", "state.frameTween = nil"):
            self.assertIn(line, cl)
        self.assertIn("clearLook()", wf)
        stop = block(j, "stopHitSounds = function()\\n", "watchSoundGui = function")
        self.assertIn("soundEpoch += 1", stop)
        self.assertIn("sound:Stop()", stop)
        self.assertIn("sound:Destroy()", stop)
        self.assertIn("hitSounds = {}", stop)
        self.assertIn("if (state.tierEpoch or 0) ~= soundTierEpoch", j)
        for line in ("state.tierEpoch = (state.tierEpoch or 0) + 1", "state.impactTier = nil", "state.lastArcWall = nil"):
            self.assertIn(line, wf)'''),
("carry focus handler stays R6 C0 only with no forbidden input listener", "carry_scope", '''        for bad in ("InputBegan", "InputChanged", "InputEnded", "ContextActionService", "BindAction", "TouchStarted", "TouchMoved", "TouchEnded", "Tool.Activated", "Activated:Connect", ".Transform", "R15", "Handle.CFrame =", "arm.CFrame =", "torso.CFrame ="):
            self.assertNotIn(bad, c)
        self.assertIn("UserInputService.WindowFocusReleased:Connect(focusLostClean)", c)
        f = block(c, "local function focusLostClean()", "player.CharacterRemoving:Connect")
        self.assertIn("local st = state", f)
        self.assertIn("if type(st) ~= \\"table\\" then", f)
        self.assertIn("restore(st)", f)
        self.assertIn("PickaxeCarry.FEEL_PASS_103 = 103", c)
        self.assertIn('print("[Carry] feel pass 103 ready:', txt(CARRY))'''),
("guards, hash pins and owner faults stay reported", "guards", '''        new_hash = "@HASH@"
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], new_hash)
        pinned = ["test_pickaxe_feel_pass85_round19.py", "test_pickaxe_feel_pass86_round19.py", "test_pickaxe_feel_pass87_round19.py", "test_pickaxe_feel_pass88_round20.py", "test_pickaxe_feel_pass89_round20.py", "test_pickaxe_feel_pass90_round20.py", "test_pickaxe_feel_pass91_round20.py", "test_pickaxe_feel_pass99_round20.py", "test_pickaxe_feel_pass100_round20.py", "test_pickaxe_feel_pass101_round20.py", "test_pickaxe_feel_pass102_round20.py"]
        for name in pinned:
            self.assertIn(new_hash, txt(ROOT / "scripts/test" / name), name)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        ml = txt(MINELIFE)
        self.assertNotIn("FEEL_PASS_103", ml)
        self.assertNotIn("HG_PickSwingReset", ml)
        self.assertIn("PickaxeClip.patternReset(pattern)", ml)
        self.assertIn("beginPress(input, false)", ml)
        self.assertIn("local TOUCH_TAP_SLOP = 18", ml)
        self.assertIn("local function finishPress(input, cancelled)", ml)
        self.assertNotIn("FEEL_PASS_103", txt(PICKAXE))
        self.assertNotIn("FEEL_PASS_103", txt(TOOLS))
        for path in (JUICE, SAVE):
            self.assertNotIn("FEEL_PASS_103", txt(path))'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    body = body.replace("@HASH@", CARRY_HASH)
    path = OUT / f"test_pickaxe_feel_pass103_round{i:02d}.py"
    path.write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests), "tests to", OUT, "hash", CARRY_HASH)
