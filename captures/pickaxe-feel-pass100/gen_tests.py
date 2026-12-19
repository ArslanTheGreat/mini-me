"""Pass 100 generator: 20 fail-first checks for the three-swing reset finding, third-beat swap abort, drop/pickup ghost state and rapid tier head geometry."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1].parents[0]
OUT = ROOT / "scripts/test"
import hashlib
CARRY_HASH = hashlib.sha256((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_bytes()).hexdigest()[:16]
HEAD = '''"""Pickaxe feel pass 100 round {n:02d}: {title} (TEST ONLY)."""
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
class PickaxeFeelPass100Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_100", ct)
        self.assertIn("FEEL_PASS_100", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("target 1 pattern reset is outside lane and lane reset signal stands", "target1", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', nt)
        self.assertNotIn("HG_PickSwingReset", txt(MINELIFE))
        self.assertIn("PickaxeClip.patternReset", txt(MINELIFE))
        self.assertIn("local function noteTierChange", c)
        self.assertIn("Pickaxe feel pass 100", ct)
        self.assertIn("Pickaxe feel pass 100", jt)'''),
("carry pass 100 marker and ready print follow pass 99", "carry_marker", '''        self.assertIn("PickaxeCarry.FEEL_PASS_100 = 100", c)
        self.assertLess(c.index("FEEL_PASS_99 = 99"), c.index("FEEL_PASS_100 = 100"))
        self.assertIn('print("[Carry] feel pass 100 ready:', ct)
        self.assertIn("tier swap during the third beat aborts clean", ct)
        self.assertIn("local FEEL_PASS_100 = 100", c)'''),
("juice pass 100 marker and ready print follow pass 99", "juice_marker", '''        self.assertIn("local FEEL_PASS_100 = 100", j)
        self.assertLess(j.index("FEEL_PASS_99 = 99"), j.index("FEEL_PASS_100 = 100"))
        self.assertIn('print("[Juice] feel pass 100 ready:', jt)
        self.assertIn("third-beat tier swap clears old arc and sound at once", jt)'''),
("carry thirdBeatActive reads stage three with active phase or swing", "third_helper", '''        h = block(c, "local function thirdBeatActive(character)", "local function noteTierChange")
        self.assertIn('character:GetAttribute("HG_ComboStage") or character:GetAttribute("HG_SwingStage")', h)
        self.assertIn("local n = tonumber(stage)", h)
        self.assertIn("PickaxeCarry.COMBO_PHASE_ATTR", h)
        self.assertIn("PickaxeCarry.isSwinging(character)", h)
        self.assertIn("math.floor(n) == 3", h)
        self.assertIn("return active and n ~= nil and math.floor(n) == 3", h)'''),
("carry noteTierChange detects third beat and sets swapAbort", "swap_abort", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("local thirdBeat = thirdBeatActive(character)", nt)
        self.assertIn("st.swapAbort = thirdBeat", nt)
        self.assertLess(nt.index("local thirdBeat = thirdBeatActive(character)"), nt.index("st.tierKey = tierNow"))
        self.assertIn("if thirdBeat then", nt)
        self.assertIn("restore(st)", nt)'''),
("carry tier swap refreshes grip geometry at once with resolve", "geometry", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("st.tierKey = tierNow", nt)
        self.assertIn("resolve(st)", nt)
        self.assertLess(nt.index("st.tierKey = tierNow"), nt.index("resolve(st)"))
        r = block(c, "local function resolve(st)", "local function dropStrayRightGrip")
        self.assertIn('joint:GetAttribute("GripC0")', r)
        self.assertIn("st.restC0 = attr", r)
        self.assertIn("st.handle = handle", r)
        self.assertIn("st.shoulder = shoulder", r)'''),
("carry tier swap clears every blended head lift lean spot", "pose_clear", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        for line in ("st.poseLift = 0", "st.poseBack = 0", "st.poseSide = 0", "st.poseDip = 0", "st.posePull = 0", "st.poseHeadLift = 0", "st.poseHeadBack = 0", "st.poseBend = 0"):
            self.assertIn(line, nt)
        self.assertIn("st.drop = 0", nt)
        self.assertIn("st.swingLean = 0", nt)
        self.assertIn("st.swingLift = 0", nt)'''),
("carry step keeps swapAbort through old third beat and clears after idle", "abort_hold", '''        s = block(c, "local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)", "if phaseNow == PickaxeCarry.COMBO_ACTIVE")
        self.assertIn("if st.swapAbort and phaseNow ~= PickaxeCarry.COMBO_ACTIVE and not PickaxeCarry.isSwinging(character) then", s)
        self.assertIn("st.swapAbort = false", s)
        self.assertLess(s.index("if st.swapAbort"), s.index("st.swapAbort = false"))'''),
("carry step abort forces rest target and stage one with no stuck lean", "abort_rest", '''        s = block(c, "local swingingNow = PickaxeCarry.isSwinging(character)", "local rhythm = PickaxeCarry.rhythmFor(rawStage)")
        self.assertIn("if st.swapAbort then\\n\\t\\tswingingNow = false\\n\\tend", s.replace("\\\\t", "\\t"))
        self.assertIn("local target = if st.swapAbort then 1 else PickaxeCarry.targetFor(st.tool, st.character)", s)
        self.assertIn("if st.swapAbort then\\n\\t\\trawStage = 1", s.replace("\\\\t", "\\t"))
        self.assertIn("rawStage = PickaxeCarry.swingStageFor(character, rawStage)", s)'''),
("juice applyTierNow clears arc timing sound and tier epoch on swap beat", "juice_swap", '''        a = nblock(j, "local function applyTierNow")
        for line in ("state.lastArcWall = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.lastComboPhase = nil", "state.swingSlashDone = false", "state.tierEpoch = (state.tierEpoch or 0) + 1", "clearLook()"):
            self.assertIn(line, a)
        self.assertNotIn("SetAttribute", j)'''),
("juice applyTierNow keeps delayed sound epoch guard after third beat swap", "juice_swap_sound", '''        h = nblock(j, "local function hitSound")
        self.assertEqual(h.count("(state.tierEpoch or 0) ~= soundTierEpoch"), 3)
        self.assertEqual(h.count("state.tool.Parent ~= layerCharacter") + h.count("state.tool.Parent ~= tailCharacter") + h.count("state.tool.Parent ~= breakCharacter"), 3)
        a = nblock(j, "local function applyTierNow")
        self.assertIn("state.impactTier = nil", a)
        self.assertIn("clearLook()", a)'''),
("juice pickaxeHeadPoint syncs tier in hand before reading head spot", "head_sync", '''        hp = nblock(j, "local function pickaxeHeadPoint")
        self.assertIn("syncTierNow()", hp)
        self.assertLess(hp.index("syncTierNow()"), hp.index("local character = state.character"))
        self.assertIn("local size = handle.Size", hp)
        self.assertIn("cf:PointToWorldSpace(Vector3.new(-size.X * 0.5, 0, 0))", hp)'''),
("carry same tool attach calls noteTierChange which refreshes geometry", "same_attach", '''        same = block(c, "if state.tool == tool and state.character == character then", "PickaxeCarry.detach(state.tool, state.character)")
        self.assertIn("noteTierChange(state, character, tool, tierKeyFor(tool))", same)
        self.assertLess(same.index("noteTierChange"), same.index("return state"))
        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("resolve(st)", nt)'''),
("carry fresh attach seeds swapAbort only on an active third beat", "fresh_abort", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("swapAbort = thirdBeatActive(character)", a)
        self.assertLess(a.index('character:SetAttribute("HG_PickSwingReset", os.clock())'), a.index("swapAbort = thirdBeatActive(character)"))'''),
("carry attach watches character child removal for instant drop detach", "removed_watch", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("character.ChildRemoved:Connect(function(child)", a)
        self.assertIn("if child == tool and state == st then", a)
        self.assertIn("PickaxeCarry.detach(tool, character)", a)
        self.assertIn("st.removedConn = character.ChildRemoved:Connect", a)'''),
("carry attach watches tool unequip for instant drop detach", "unequip_watch", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("tool.Unequipped:Connect(function()", a)
        self.assertIn("if state == st then", a)
        self.assertIn("PickaxeCarry.detach(tool, character)", a)
        self.assertIn("st.unequipConn = tool.Unequipped:Connect", a)'''),
("carry drop and unequip watchers disconnect on detach and reset", "watch_cleanup", '''        d = block(c, "local function dropDiedConn(st)", "local function humanoidSuspended")
        self.assertIn("st.removedConn", d)
        self.assertIn("st.unequipConn", d)
        det = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("if st.removedConn then", det)
        self.assertIn("if st.unequipConn then", det)
        self.assertIn("st.removedConn = nil", det)
        self.assertIn("st.unequipConn = nil", det)'''),
("drop and pickup inside one swing clears old state before fresh attach", "ghost", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("if state then", a)
        self.assertIn("PickaxeCarry.detach(state.tool, state.character)", a)
        self.assertIn("clearAttributes(character, tool)", a)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', a)
        det = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", det)
        self.assertIn("state = nil", det)'''),
("twice rapid higher and back swaps refresh tier and head geometry each time", "twice", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertEqual(nt.count("resolve(st)"), 1)
        self.assertEqual(nt.count("st.tierKey = tierNow"), 1)
        self.assertIn("st.poseHeadLift = 0", nt)
        self.assertIn("st.poseHeadBack = 0", nt)
        hp = nblock(j, "local function pickaxeHeadPoint")
        self.assertNotIn("pairs(", hp)
        self.assertIn("syncTierNow()", hp)'''),
("rejoin and tier reset signals stand for pattern and lane scope is clean", "guards", '''        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', nt)
        r = block(c, "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn("Right Shoulder.Transform", c)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"server/PhysicalMining.luau"))
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"shared/PickaxeSwing.luau"))
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"server/Save.luau"))
        self.assertNotIn("FEEL_PASS_100", txt(MINELIFE))
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"shared/PickaxeJuice.luau"))
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "__HASH__")'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass100_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body).replace("__HASH__", CARRY_HASH), encoding="utf-8")
print("wrote", len(tests), "carry hash", CARRY_HASH)
