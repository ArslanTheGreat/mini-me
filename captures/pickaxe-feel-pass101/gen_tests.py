"""Pass 101 generator: 20 fail-first checks for death respawn carry, stowed teleport, stowed tier swap and respawn juice."""
from pathlib import Path
import hashlib
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
HEAD = '''"""Pickaxe feel pass 101 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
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
class PickaxeFeelPass101Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("target 1 death resets carry pose and pattern reset stays owner decision", "target1", '''        died = block(c, "local dying = state", 'PickaxeCarry.detach(tool, character)')
        self.assertIn("if dying and dying.character == character then", died)
        self.assertIn("dying.wasSwinging = false", died)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', c)
        self.assertIn("PickaxeCarry.reset()", block(c, "local dying = state", "st.diedConn = diedConn"))
        self.assertNotIn("HG_PickSwingReset", txt(MINELIFE))
        self.assertIn("PickaxeClip.patternReset", txt(MINELIFE))
        self.assertNotIn("FEEL_PASS_101", txt(MINELIFE))'''),
("carry pass 101 marker and ready print follow pass 100", "carry_marker", '''        self.assertIn("PickaxeCarry.FEEL_PASS_101 = 101", c)
        self.assertLess(c.index("FEEL_PASS_100 = 100"), c.index("FEEL_PASS_101 = 101"))
        self.assertIn('print("[Carry] feel pass 101 ready:', ct)
        self.assertIn("death clears carry pose and lean", ct)
        self.assertIn("teleport keeps stow pose and tier key", ct)
        self.assertIn("stowed tier swap stays stowed on the new tier", ct)'''),
("juice pass 101 marker and ready print follow pass 100", "juice_marker", '''        self.assertIn("local FEEL_PASS_101 = 101", j)
        self.assertLess(j.index("FEEL_PASS_100 = 100"), j.index("FEEL_PASS_101 = 101"))
        self.assertIn('print("[Juice] feel pass 101 ready:', jt)
        self.assertIn("death stops every pooled sound and bumps the sound epoch", jt)
        self.assertIn("next swing uses the held tier", jt)'''),
("death callback clears lean drop lift weight swapAbort and all pose fields", "death_pose", '''        died = block(c, "local dying = state", "st.diedConn = diedConn")
        for line in ("dying.shoulderWake = 0", "dying.returnHold = 0", "dying.drop = 0", "dying.swingLean = 0", "dying.swingLift = 0", "dying.weight = 0", "dying.swapAbort = false", "dying.poseLift = 0", "dying.poseBack = 0", "dying.poseSide = 0", "dying.poseDip = 0", "dying.posePull = 0", "dying.poseHeadLift = 0", "dying.poseHeadBack = 0", "dying.poseBend = 0"):
            self.assertIn(line, died)
        self.assertLess(died.index("dying.wasSwinging = false"), died.index("PickaxeCarry.detach(tool, character)"))'''),
("death callback detaches then resets so no old carry state ghost survives", "death_reset", '''        died = block(c, "local dying = state", "st.diedConn = diedConn")
        self.assertLess(died.index("PickaxeCarry.detach(tool, character)"), died.index("PickaxeCarry.reset()"))
        self.assertEqual(died.count("PickaxeCarry.reset()"), 1)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', died)
        r = nblock(c, "function PickaxeCarry.reset()")
        self.assertIn("state = nil", r)
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertIn("local pack = player:FindFirstChildOfClass(\\"Backpack\\")", r)'''),
("fresh respawn carry attaches clean with zero lean and one swing reset", "respawn_carry", '''        added = block(c, "player.CharacterAdded:Connect(function()", "local okSpawn = pcall")
        self.assertIn("PickaxeCarry.reset()", added)
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("local keepStow = false", a)
        self.assertIn("weight = 0", a)
        self.assertIn("wasSwinging = false", a)
        self.assertIn("drop = 0", a)
        self.assertIn("swingLean = 0", a)
        self.assertIn("swingLift = 0", a)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', a)
        self.assertLess(a.index("clearAttributes(character, tool)"), a.index('character:SetAttribute("HG_PickSwingReset", os.clock())'))'''),
("juice death stops pooled sounds and bumps tier epoch and arc clock", "juice_death", '''        jd = block(j, "humanoid.Died:Connect(function()", "state.character = nil")
        self.assertIn("releaseTool()", jd)
        self.assertIn("stopHitSounds()", jd)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", jd)
        self.assertIn("state.impactTier = nil", jd)
        self.assertIn("state.lastArcWall = nil", jd)
        self.assertLess(jd.index("releaseTool()"), jd.index("stopHitSounds()"))'''),
("juice respawn character added stops old sounds before the bind wait", "juice_respawn", '''        ca = block(j, "player.CharacterAdded:Connect(function(character)", "watchCharacter(character)")
        self.assertIn("stopHitSounds()", ca)
        self.assertIn("releaseTool()", ca)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", ca)
        self.assertIn("state.impactTier = nil", ca)
        self.assertIn("state.lastArcWall = nil", ca)
        self.assertIn("clearLook()", ca)
        self.assertIn("disconnectAll()", ca)
        self.assertLess(ca.index("stopHitSounds()"), ca.index("task.wait(0.6)"))'''),
("old delayed juice sound callbacks stay dead with sound epoch and tool parent guards", "juice_guards", '''        h = nblock(j, "local function hitSound")
        self.assertEqual(h.count("soundEpoch ~= hitSoundEpoch"), 3)
        self.assertEqual(h.count("(state.tierEpoch or 0) ~= soundTierEpoch or tierKeyInHand() ~= soundTierKey"), 3)
        self.assertIn("local hitSoundEpoch = soundEpoch", h)
        self.assertIn("local soundTierEpoch = state.tierEpoch or 0", h)
        st = block(j, "local SOUND_PITCH_MAX", "watchSoundGui = function(target)")
        self.assertIn("soundEpoch += 1", st)
        self.assertIn("sound:Stop()", st)
        self.assertIn("sound:Destroy()", st)'''),
("next swing after respawn binds held tier and syncs head point", "next_tier", '''        b = nblock(j, "local function bindTool(tool)")
        self.assertIn("local tierNow = tierKeyOf(tool)", b)
        self.assertIn("applyTierNow(tierNow, toolChanged)", b)
        self.assertIn("state.tierKey = tierKeyOf(tool)", b)
        hp = nblock(j, "local function pickaxeHeadPoint")
        self.assertIn("syncTierNow()", hp)
        self.assertLess(hp.index("syncTierNow()"), hp.index("local character = state.character"))
        self.assertIn("local soundTierKey = syncTierNow() or state.tierKey", nblock(j, "local function hitSound"))'''),
("stowedNow helper checks not swinging and full carry weight", "stowed_helper", '''        h = nblock(c, "local function stowedNow(st)")
        self.assertIn('if type(st) ~= "table" then', h)
        self.assertIn("st.wasSwinging ~= true", h)
        self.assertIn("(tonumber(st.weight) or 0) >= 0.99", h)
        self.assertIn("return st.wasSwinging ~= true and (tonumber(st.weight) or 0) >= 0.99", h)'''),
("teleport while stowed keeps full carry weight and tier key", "teleport_stow", '''        t = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        self.assertIn("local stowedBefore = st.wasSwinging ~= true and (tonumber(st.weight) or 0) >= 0.99", t)
        self.assertIn("local keptTierKey = st.tierKey", t)
        self.assertIn("if stowedBefore then", t)
        self.assertIn("st.weight = 1", t)
        self.assertIn("st.shoulderWake = 1", t)
        self.assertIn("st.tierKey = keptTierKey", t)
        self.assertNotIn("restore(st)", t)
        self.assertLess(t.index("local stowedBefore"), t.index("st.lastTorsoLook = nil"))'''),
("teleport or zone clears swing motion but keeps stowed carry pose", "teleport_motion", '''        t = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        for field in ("st.drop = 0", "st.swingLean = 0", "st.swingLift = 0", "st.pace = 0", "st.run = 0", "st.strafe = 0", "st.back = 0", "st.turn = 0", "st.pivot = 0", "st.accel = 0", "st.lastSpeed = nil"):
            self.assertIn(field, t)
        self.assertNotIn("st.weight = 0", t)
        self.assertNotIn("st.tierKey = nil", t)
        self.assertLess(t.index("st.lastSpeed = nil"), t.index("character:SetAttribute(\\"HG_PickSwingReset\\""))'''),
("zone teleport writes one swing reset and keeps the held tier through step", "zone_reset", '''        t = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        self.assertEqual(t.count('character:SetAttribute("HG_PickSwingReset"'), 1)
        self.assertIn("st.wasSwinging = false", t)
        self.assertIn("st.returnHold = 0", t)
        s = nblock(c, "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', s)
        self.assertIn("local target = if st.swapAbort then 1 else PickaxeCarry.targetFor(st.tool, st.character)", s)'''),
("tier swap while stowed keeps carry weight and uses new tier geometry", "swap_stow", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("local keepStow = stowedNow(st) and not thirdBeat", nt)
        self.assertIn("resolve(st)", nt)
        self.assertIn("if keepStow then", nt)
        self.assertIn("st.wasSwinging = false", nt)
        self.assertIn("st.weight = 1", nt)
        self.assertIn("st.shoulderWake = 1", nt)
        self.assertIn("st.swapAbort = false", nt)
        self.assertLess(nt.index("local keepStow"), nt.index("st.tierKey = tierNow"))
        self.assertLess(nt.index("resolve(st)"), nt.index("if keepStow then"))'''),
("stowed tier swap starts no swing and writes one reset without restore", "swap_no_swing", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertEqual(nt.count('character:SetAttribute("HG_PickSwingReset", os.clock())'), 1)
        self.assertIn("if thirdBeat then", nt)
        self.assertIn("restore(st)", nt)
        self.assertNotIn("st.weight = 0", nt)
        self.assertNotIn("targetFor", nt)
        self.assertIn("local target = if st.swapAbort then 1 else PickaxeCarry.targetFor(st.tool, st.character)", c)
        self.assertIn('local pose = if weight <= 0 then "grip" elseif target == 1 and weight >= 1 then "carry"', c)'''),
("cross tool stowed swap seeds new state weight one and no swing", "attach_stow", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("local keepStow = false", a)
        self.assertIn("keepStow = stowedNow(state) and state.character == character and not PickaxeCarry.isSwinging(character)", a)
        self.assertLess(a.index("keepStow = stowedNow(state)"), a.index("PickaxeCarry.detach(state.tool, state.character)"))
        seed = block(a, "if keepStow then", "local startAir = 0")
        self.assertIn("st.weight = 1", seed)
        self.assertIn("st.shoulderWake = 1", seed)
        self.assertIn("st.swapAbort = false", seed)
        self.assertEqual(seed.count("st.weight = 1"), 1)
        self.assertNotIn("st.weight = 0", seed)'''),
("juice bind uses held tier key and applies tier before tool field", "bind_tier", '''        b = nblock(j, "local function bindTool(tool)")
        self.assertIn("local tierNow = tierKeyOf(tool)", b)
        self.assertIn("local toolChanged = state.tool ~= nil and state.tool ~= tool", b)
        self.assertIn("if state.tierKey ~= tierNow or toolChanged then", b)
        self.assertIn("applyTierNow(tierNow, toolChanged)", b)
        self.assertIn("state.tierKey = tierKeyOf(tool)", b)
        a = nblock(j, "local function applyTierNow")
        self.assertIn("state.tierKey = key", a)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", a)
        self.assertIn("clearLook()", a)'''),
("juice death clears look and character before delayed callbacks can run", "death_order", '''        jd = block(j, "humanoid.Died:Connect(function()", "print(\\"[Juice] died:")
        self.assertIn("stopHitSounds()", jd)
        self.assertIn("state.character = nil", jd)
        self.assertIn("disconnectAll()", jd)
        self.assertIn("clearLook()", jd)
        self.assertLess(jd.index("stopHitSounds()"), jd.index("state.character = nil"))
        self.assertLess(jd.index("state.character = nil"), jd.index("disconnectAll()"))'''),
("pass 101 guards hold across lane, protected files and parity copies", "guards", '''        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        for name in ("MineLifeClient.luau", "PickaxeJuice.luau"):
            self.assertNotIn("FEEL_PASS_101", txt(BETA/"client"/name if name == "MineLifeClient.luau" else BETA/"shared"/name))
        self.assertNotIn("FEEL_PASS_101", txt(BETA/"shared/Pickaxe.luau"))
        self.assertNotIn("FEEL_PASS_101", txt(BETA/"shared/Tools.luau"))
        self.assertNotIn("FEEL_PASS_101", txt(BETA/"shared/PickaxeSwing.luau"))
        self.assertNotIn("FEEL_PASS_101", txt(BETA/"server/Save.luau"))
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "__HASH__")'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass101_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body).replace("__HASH__", CARRY_HASH), encoding="utf-8")
print("wrote", len(tests), "carry hash", CARRY_HASH)
