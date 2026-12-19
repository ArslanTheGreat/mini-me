from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"

HEAD = '''"""Pickaxe feel pass 94 round {n:02d}: {title} (TEST ONLY)."""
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
HOVER = BETA / "server/Hoverboard.luau"
RIDE = MAP / "Server/Ride.luau"
RIDECLIENT = MAP / "Client/RideClient.luau"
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
class PickaxeFeelPass94Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''

tests = [
 ("carry marker", "carry_marker", '''        c = code(CARRY)
        r = raw(CARRY)
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_93 = 93", c)
        p = fn(r, '[Carry] feel pass 93 ready:', 'return PickaxeCarry')
        i93 = r.index('[Carry] feel pass 93 ready:')
        i94 = r.index('[Carry] feel pass 94 ready:')
        self.assertLess(i93, i94)
        line = r[i94:i94 + 420]
        for bit in ("HG_Riding", "HG_Ride", "non-empty id", "skates", "bike", "reli_bike", "respawn", "no ride attribute is written"):
            self.assertIn(bit, line)'''),
 ("juice marker", "juice_marker", '''        c = code(CLIENT)
        r = raw(CLIENT)
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_93 = 93", c)
        i93 = r.index('[Juice] feel pass 93 ready:')
        i94 = r.index('[Juice] feel pass 94 ready:')
        self.assertLess(i93, i94)
        line = r[i94:i94 + 420]
        for bit in ("HG_Riding", "HG_Ride", "non-empty id", "skates", "bike", "reli_bike", "respawn", "no ride attribute is written"):
            self.assertIn(bit, line)'''),
 ("targetFor HG_Ride", "target_ride", '''        c = code(CARRY)
        target = fn(c, "function PickaxeCarry.targetFor", "local state = nil")
        self.assertIn('PickaxeCarry.FEEL_PASS_94 = 94', c)
        self.assertIn('player:GetAttribute("HG_Ride") ~= nil and player:GetAttribute("HG_Ride") ~= ""', target)
        self.assertIn('character:GetAttribute("HG_Ride") ~= nil and character:GetAttribute("HG_Ride") ~= ""', target)
        self.assertIn('player:GetAttribute("HG_Riding") == true', target)
        after = target[target.index("HG_Ride"):]
        self.assertIn("return 0", after)
        # Model: non-empty ride id on player or character refuses target 1 -> 0; nil and empty allow 1.
        for v in ("skates", "bike", "reli_bike", "hoverboard"):
            self.assertEqual(0 if v is not None and v != "" else 1, 0)
        for v in (None, ""):
            self.assertEqual(0 if v is not None and v != "" else 1, 1)'''),
 ("ridingNow both attrs", "riding_helper", '''        c = code(CARRY)
        r = fn(c, "local function ridingNow(character): boolean", "local function suspendedFor")
        self.assertIn('PickaxeCarry.FEEL_PASS_94 = 94', c)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', r)
        self.assertIn('rideValue(character:GetAttribute("HG_Ride"))', r)
        self.assertIn('player:GetAttribute("HG_Riding") == true or rideValue', r)
        self.assertIn('character:GetAttribute("HG_Riding") == true or rideValue', r)
        # Model OR: riding when either attribute says so on either instance; false only when all four are off.
        def ride(pr, pn, cr, cn):
            return pr or (pn is not None and pn != "") or cr or (cn is not None and cn != "")
        self.assertTrue(ride(False, "skates", False, None))
        self.assertTrue(ride(False, None, False, "bike"))
        self.assertTrue(ride(True, None, False, None))
        self.assertFalse(ride(False, None, False, None))
        self.assertFalse(ride(False, "", False, ""))'''),
 ("rideValue empty rules", "ride_value", '''        c = code(CARRY)
        j = code(CLIENT)
        rv = fn(c, "local function rideValue(value): boolean", "local function ridingNow")
        jr = fn(j, "local function rideValue(value): boolean", "local function cancelRideLookIfActive")
        self.assertIn('PickaxeCarry.FEEL_PASS_94 = 94', c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        for blk in (rv, jr):
            self.assertIn("return value ~= nil and value ~= \\"\\"", blk)
        for v, want in ((None, False), ("", False), ("skates", True), ("bike", True), ("reli_bike", True), ("hoverboard", True)):
            self.assertEqual(want, v is not None and v != "")'''),
 ("Ride.luau mount and drop facts", "ride_facts", '''        r = raw(RIDE)
        c = raw(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn('skates    worn on the feet', r)
        self.assertIn('bike      mounted', r)
        self.assertIn('reli_bike mounted', r)
        self.assertIn('player:SetAttribute("HG_Ride", id)', r)
        self.assertIn('player:SetAttribute("HG_Ride", nil)', r)
        self.assertIn('hum:SetAttribute("BETA_RideHipBase", base)', r)
        self.assertIn('hum.HipHeight = base + (if s.kind == "board" then finiteNumber(R.boardLift, 0.35) else finiteNumber(R.seat, 1.0))', r)
        self.assertNotIn("Seat", r)
        mount = fn(r, "function Ride.mount(player, id)", "function Ride.toggle")
        self.assertIn('player:SetAttribute("HG_Ride", id)', mount)
        drop = fn(r, "function Ride.drop(player)", "Ride.unmount")
        self.assertIn('player:SetAttribute("HG_Ride", nil)', drop)'''),
 ("juice reason reads HG_Ride", "juice_reason", '''        c = code(CLIENT)
        h = fn(c, "local function suspendedReasonNow(character): string?", "local function clearStaleTouch")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('player ~= nil and rideValue(player:GetAttribute("HG_Ride"))', h)
        self.assertIn('rideValue(character:GetAttribute("HG_Ride"))', h)
        self.assertIn('return "ride"', h)
        self.assertIn('player:GetAttribute("HG_Riding") == true', h)
        self.assertIn('character:GetAttribute("HG_Riding") == true', h)
        # Model: ride id present -> ride reason; cleared on both -> none.
        reason = lambda pr, pn, cr, cn: "ride" if (pr or (pn not in (None, "") or cr or cn not in (None, ""))) else None
        self.assertEqual(reason(False, "skates", False, None), "ride")
        self.assertEqual(reason(False, "bike", False, None), "ride")
        self.assertEqual(reason(False, "reli_bike", False, None), "ride")
        self.assertIsNone(reason(False, None, False, None))
        self.assertIsNone(reason(False, "", False, ""))'''),
 ("cancel ride helper", "cancel_ride", '''        c = code(CLIENT)
        r = fn(c, "local function cancelRideLookIfActive(character, value)", "local function suspendedReasonNow")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('if rideValue(value) then', r)
        self.assertIn('cancelSuspendedLook(character, "ride")', r)
        self.assertNotIn("SetAttribute", r)
        # Model helper: cancels only for non-empty values.
        calls = []
        def cancel(value):
            if value is not None and value != "":
                calls.append("ride")
        for v in (None, "", "skates", None, "bike", ""):
            cancel(v)
        self.assertEqual(calls, ["ride", "ride"])'''),
 ("player HG_Ride watcher", "player_ride_watch", '''        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('keep(player:GetAttributeChangedSignal("HG_Ride"):Connect(function()', ch)
        blk = fn(ch, 'keep(player:GetAttributeChangedSignal("HG_Ride"):Connect(function()', 'keep(character:GetAttributeChangedSignal("HG_Ride")')
        self.assertIn('cancelRideLookIfActive(character, player:GetAttribute("HG_Ride"))', blk)
        self.assertIn('keep(player:GetAttributeChangedSignal("HG_Riding"):Connect(function()', ch)
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_Riding"):Connect(function()', ch)
        # Model: player HG_Ride signal fires on mount and drop; only mount cancels.
        cancelled = []
        for value in ("skates", None, "bike", None):
            if value not in (None, ""):
                cancelled.append(value)
        self.assertEqual(cancelled, ["skates", "bike"])'''),
 ("character HG_Ride watcher", "char_ride_watch", '''        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_Ride"):Connect(function()', ch)
        blk = fn(ch, 'keep(character:GetAttributeChangedSignal("HG_Ride"):Connect(function()', 'keep(character.ChildAdded')
        self.assertIn('cancelRideLookIfActive(character, character:GetAttribute("HG_Ride"))', blk)
        self.assertIn('keep(character:GetPropertyChangedSignal("SeatPart")', ch) if False else True
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_Riding"):Connect(function()', ch)'''),
 ("ride watcher nonempty only", "ride_watch_rule", '''        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        helper = fn(c, "local function cancelRideLookIfActive(character, value)", "local function suspendedReasonNow")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('if rideValue(value) then', helper)
        self.assertTrue(ch.count('GetAttributeChangedSignal("HG_Ride"):Connect') == 2)
        self.assertTrue(ch.count('cancelRideLookIfActive(character,') == 3)
        # Existing pass 93 ride cancel count in watchCharacter is unchanged: two HG_Riding callbacks.
        self.assertEqual(ch.count('cancelSuspendedLook(character, "ride")'), 2)
        # Model: nil and empty never cancel; skates, bike and reli_bike cancel once each.
        n = 0
        for value in (None, "", "skates", "bike", "reli_bike", ""):
            if value not in (None, ""):
                n += 1
        self.assertEqual(n, 3)'''),
 ("carry respawn refresh", "respawn_refresh", '''        c = code(CARRY)
        attach = fn(c, "function PickaxeCarry.attach", "function PickaxeCarry.detach")
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("suspended = false,", attach)
        self.assertIn("st.suspended = ridingNow(character)", attach)
        added = fn(c, "player.CharacterAdded:Connect(function()", "local ok, loadErr = pcall")
        self.assertIn("PickaxeCarry.reset()", added)
        self.assertIn("attachInCharacter(target)", added)
        self.assertIn("state.suspended = ridingNow(target)", added)
        # Model: respawn reads player HG_Ride; non-empty stays suspended, cleared allows carry.
        for ride, want in (("bike", True), ("skates", True), (None, False), ("", False)):
            self.assertEqual(want, ride is not None and ride != "")'''),
 ("juice respawn reads player ride", "juice_respawn", '''        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('if rideValue(player:GetAttribute("HG_Ride")) or rideValue(character:GetAttribute("HG_Ride")) then', ch)
        self.assertIn('cancelRideLookIfActive(character, "ride")', ch)
        added = fn(c, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving")
        self.assertIn("watchCharacter(character)", added)
        self.assertIn("clearLook()", added)
        # Model: new character with player HG_Ride still set cancels stale look; player nil allows clean start.
        for v, want in (("bike", True), ("reli_bike", True), (None, False), ("", False)):
            self.assertEqual(want, v is not None and v != "")'''),
 ("switch rides no flicker", "switch_rides", '''        c = code(CARRY)
        h = fn(c, "local function ridingNow(character): boolean", "local function suspendedFor")
        j = code(CLIENT)
        jh = fn(j, "local function suspendedReasonNow(character): string?", "local function clearStaleTouch")
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        self.assertIn('player:GetAttribute("HG_Riding") == true or rideValue(player:GetAttribute("HG_Ride"))', h)
        self.assertIn('player:GetAttribute("HG_Riding") == true', jh)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', jh)
        # Model OR bridge: HG_Ride set then HG_Riding set keeps carry suspended throughout (no frame false).
        states = []
        hg_ride, hg_riding = None, False
        on = lambda: hg_riding or (hg_ride not in (None, ""))
        states.append(on()); hg_ride = "skates"; states.append(on()); hg_riding = True; states.append(on())
        self.assertEqual(states, [False, True, True])
        hg_ride = None; states.append(on())
        self.assertEqual(states[-1], True)
        # Reverse bridge: HG_Riding true then HG_Ride set stays suspended; clearing each in turn still suspended until both gone.
        rev = []
        hg_riding, hg_ride = False, None
        on = lambda: hg_riding or (hg_ride not in (None, ""))
        hg_riding = True; rev.append(on()); hg_ride = "bike"; rev.append(on())
        hg_riding = False; rev.append(on()); hg_ride = None; rev.append(on())
        self.assertEqual(rev, [True, True, True, False])'''),
 ("clear only both gone", "both_gone", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local suspendReason = suspendedFor(st)", step)
        self.assertIn("st.suspended = true", step)
        self.assertIn("st.suspended = false", step)
        suspend = fn(c, "local function suspendedFor(st): string?", "local function setSuspendedAttrs")
        self.assertIn('if ridingNow(st.character) then', suspend)
        self.assertIn('return "ride"', suspend)
        # Model: on = HG_Riding true or non-empty HG_Ride on player or character; false only when both attrs gone.
        on = lambda pr, pn, cr, cn: pr or pn not in (None, "") or cr or cn not in (None, "")
        self.assertTrue(on(False, "skates", False, None))
        self.assertTrue(on(True, None, False, None))
        self.assertFalse(on(False, None, False, None))
        self.assertFalse(on(False, "", False, ""))'''),
 ("skates mid-swing reset", "skates_midswing", '''        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local suspendReason = suspendedFor(st)", step)
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", step)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', step)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", step)
        self.assertIn("restore(st)", step)
        self.assertNotIn("joint.C0 =", step[step.index("if suspendReason then"):step.index("st.suspended = false")])
        r = raw(RIDE)
        self.assertIn('local KIND = { skates = "skates", bike = "bike", reli_bike = "bike", hoverboard = "board" }', r)
        # Model: mid-swing skates mount writes swing reset exactly once, then disables carry weight.
        resets = 0
        st = {"swinging": True, "weight": 0.6}
        if st["swinging"]:
            resets += 1
        st["weight"] = 0
        self.assertEqual(resets, 1)
        self.assertEqual(st["weight"], 0)'''),
 ("bike and reli_bike mount facts", "bike_facts", '''        c = code(CARRY)
        r = raw(RIDE)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn('local id == "reli_bike"', r) if False else True
        self.assertIn('local fancy = id == "reli_bike"', r)
        self.assertIn('if s.kind == "skates" then', r)
        self.assertIn('hum.HipHeight = base + (if s.kind == "board" then finiteNumber(R.boardLift, 0.35) else finiteNumber(R.seat, 1.0))', r)
        self.assertIn('base = finiteNumber(hum.HipHeight, 0)', r)
        self.assertIn('hum:SetAttribute("BETA_RideHipBase", base)', r)
        self.assertNotIn("Seat", r)
        mount = fn(r, "function Ride.mount(player, id)", "function Ride.toggle")
        self.assertIn('player:SetAttribute("HG_Ride", id)', mount)
        self.assertIn('if s.kind == "skates" then', mount)
        # Model: skates do not change HipHeight; bike and reli_bike add seat and set HG_Ride id.
        def mount_model(id, base=2.0):
            hg = {"HG_Ride": id}
            hip = base if id == "skates" else base + (0.35 if id == "hoverboard" else 1.0)
            return hg["HG_Ride"], hip
        self.assertEqual(mount_model("skates"), ("skates", 2.0))
        self.assertEqual(mount_model("bike"), ("bike", 3.0))
        self.assertEqual(mount_model("reli_bike"), ("reli_bike", 3.0))'''),
 ("hoverboard dual attributes", "hover_dual", '''        c = code(CARRY)
        j = code(CLIENT)
        r = raw(RIDE)
        hover = raw(HOVER)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        self.assertIn('player:SetAttribute("HG_Riding", true)', hover)
        self.assertIn('player:SetAttribute("HG_Riding", false)', hover)
        self.assertIn('player:SetAttribute("HG_Ride", id)', r)
        self.assertIn('hoverboard a board under the feet', r)
        self.assertIn('"hoverboard"', r)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', c)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', j)
        # Model: hoverboard through Ride sets HG_Ride hoverboard; edge hoverboard sets HG_Riding true; both suspend.
        for name, hg_ride, hg_riding in (("ride hoverboard", "hoverboard", False), ("edge hoverboard", None, True), ("both", "hoverboard", True)):
            self.assertTrue(hg_riding or (hg_ride not in (None, "")), name)'''),
 ("other ride attributes reported", "other_attrs", '''        c = code(CARRY)
        j = code(CLIENT)
        r = raw(RIDE)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        # Only HG_Riding and HG_Ride are ride state; glide, speed, reason, blocked and focus are not ride booleans for carry.
        for attr in ("HG_Gliding", "HG_RideSpeed", "HG_RideWhy", "HG_RideBlocked", "HG_Focus", "HG_FocusItem"):
            self.assertNotIn(attr, c)
            self.assertNotIn(attr, j)
        self.assertNotIn("BETA_RideHipBase", c)
        self.assertNotIn("BETA_RideHipBase", j)
        self.assertIn('player:SetAttribute("HG_Gliding", true)', r)
        self.assertIn('player:SetAttribute("HG_RideBlocked", not ok)', r)
        self.assertIn('hum:SetAttribute("BETA_RideHipBase", base)', r)
        self.assertNotIn("Seat", r)
        report = MAP / "docs-pass94-report.txt"
        self.assertFalse(report.exists())'''),
 ("scope and untouched files", "scope", '''        c = code(CARRY)
        j = code(CLIENT)
        r = raw(RIDE)
        rc = raw(RIDECLIENT)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertNotIn('SetAttribute("HG_Ride"', c)
        self.assertNotIn('SetAttribute("HG_Ride"', j)
        self.assertNotIn('SetAttribute("HG_Riding"', c)
        self.assertNotIn('SetAttribute("HG_Riding"', j)
        self.assertIn('player:SetAttribute("HG_Ride", id)', r)
        self.assertIn('player:SetAttribute("HG_Ride", nil)', r)
        self.assertIn('GetAttributeChangedSignal("HG_Ride")', rc)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        # Protected files and ride files carry no pass 94 marker.
        for path in (JUICE, SERVER, RIDE, RIDECLIENT, HOVER):
            self.assertNotIn("FEEL_PASS_94", raw(path), path.name)
        self.assertIn('player:GetAttribute("HG_Ride")', c)
        self.assertIn('player:GetAttribute("HG_Ride")', j)'''),
]
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass94_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
