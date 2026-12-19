"""Pass 96 generator: 20 fail-first passes for world-state survival, suspended tier swap and toast timing."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 96 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PHYS = BETA / "server/PhysicalMining.luau"
MINE = BETA / "server/MiningService.luau"
HUD = MAP / "Client/HUD.luau"
SAVE = BETA / "server/Save.luau"
MOTION = BETA / "client/WorldMotionClient.luau"
MINE_CLIENT = BETA / "client/MineLifeClient.luau"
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
class PickaxeFeelPass96Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_96", ct)
        self.assertIn("FEEL_PASS_96", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("carry pass 96 marker and ready line follows pass 95", "markers", '''        self.assertIn("PickaxeCarry.FEEL_PASS_96 = 96", c)
        self.assertLess(c.index("FEEL_PASS_95 = 95"), c.index("FEEL_PASS_96 = 96"))
        self.assertLess(c.index("FEEL_PASS_96 = 96"), c.index('print("[Carry] feel pass 96 ready:'))
        self.assertIn("respawn, rejoin and zone teleport clear swing carry motion", ct)'''),
("juice pass 96 marker and ready line follows pass 95", "juice_markers", '''        self.assertIn("local FEEL_PASS_96 = 96", j)
        self.assertLess(j.index("FEEL_PASS_95 = 95"), j.index("FEEL_PASS_96 = 96"))
        self.assertIn('print("[Juice] feel pass 96 ready:', jt)
        self.assertIn("no attribute is written", jt)'''),
("zone teleport resets carry swing motion and last speed once", "teleport_motion", '''        s = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        for field in ["st.drop = 0", "st.swingLean = 0", "st.swingLift = 0", "st.pace = 0", "st.run = 0", "st.strafe = 0", "st.back = 0", "st.turn = 0", "st.pivot = 0", "st.accel = 0", "st.lastSpeed = nil"]:
            self.assertIn(field, s)
        self.assertLess(s.index("st.lastSpeed = nil"), s.index('character:SetAttribute("HG_PickSwingReset"'))
        self.assertEqual(s.count('character:SetAttribute("HG_PickSwingReset"'), 1)
        self.assertIn("local teleportDist = tonumber(PickaxeCarry.TELEPORT_DIST) or 60", c)'''),
("street plaza Cutting House and Great Tree route jumps exceed teleport distance", "zones", '''        s = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        self.assertIn("local jumpDist = math.sqrt(dx * dx + dy * dy + dz * dz)", c)
        m = code(MOTION)
        self.assertIn('return "street"', m)
        self.assertIn('return "plaza"', m)
        self.assertIn('return "climb"', m)
        pts = [(3760, 14, 930), (4000, 10, 750), (3980, 14, 960), (4180, 30, 940)]
        for i in range(len(pts)):
            for k in range(i + 1, len(pts)):
                self.assertGreater(math.dist(pts[i], pts[k]), 60.0, (pts[i], pts[k]))'''),
("zone teleport keeps the new tier and does not clear carry tier", "teleport_tier", '''        s = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        self.assertNotIn('SetAttribute("HG_PickCarryTier", nil)', s)
        self.assertNotIn("clearAttributes", s)
        self.assertIn("st.wasSwinging = false", s)
        self.assertIn("st.shoulderWake = 0", s)
        self.assertIn("st.returnHold = 0", s)
        self.assertIn("st.lastTorsoLook = nil", s)'''),
("carry attach refresh treats an open prompt as suspended at once", "attach_prompt", '''        a = block(c, "st.suspended = ridingNow(character)", "ensureBound()")
        self.assertIn("st.suspended = ridingNow(character)", a)
        self.assertIn("if promptOpenNow() then", a)
        self.assertLess(a.index("st.suspended = ridingNow(character)"), a.index("if promptOpenNow() then"))
        self.assertLess(a.index("if promptOpenNow() then"), a.index("st.suspended = true"))
        self.assertLess(a.index("st.suspended = true"), a.index("if st.suspended then"))'''),
("carry attach reports the swapped tier key before any step", "attach_tier", '''        a = block(c, "st.suspended = ridingNow(character)", "ensureBound()")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', a)
        self.assertLess(a.index('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))'), a.index("if st.suspended then"))
        tail = a[a.index('HG_PickCarryTier'):a.index('HG_PickCarryTier') + 120]
        self.assertNotIn('or "wood"', tail)'''),
("character added on respawn also reads prompt open", "char_added_prompt", '''        b = block(c, "player.CharacterAdded:Connect(function()", "local ok, loadErr")
        self.assertIn("state.suspended = ridingNow(target)", b)
        self.assertIn("if promptOpenNow() then", b)
        self.assertIn("state.suspended = true", b)
        self.assertLess(b.index("state.suspended = ridingNow(target)"), b.index("if promptOpenNow() then"))'''),
("rejoin bind path attaches and binds carry once with clean state", "rejoin_bind", '''        b = block(c, "local function attachInCharacter", "player.CharacterRemoving:Connect")
        self.assertIn("PickaxeCarry.attach(child, character)", b)
        self.assertIn('ToolId") == "pickaxe"', b)
        self.assertIn("PickaxeCarry.reset()", c[c.index("player.CharacterAdded:Connect(function()"):c.index("local ok, loadErr")])
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("local st = {", a)
        self.assertIn("state = st", a)
        pos = c.index("st.suspended = ridingNow(character)")
        self.assertLess(c.rindex("state = st", 0, pos), pos)
        self.assertIn("return state", a)'''),
("juice watch character clears arc clock on respawn or rejoin", "juice_watch", '''        w = block(j, "local function watchCharacter", "keep(character.ChildRemoved")
        self.assertIn("state.character = character", w)
        self.assertIn("state.swingSlashDone = false", w)
        self.assertIn("state.lastSwingWall = nil", w)
        self.assertIn("state.lastArcWall = nil", w)
        self.assertLess(w.index("state.lastSwingWall = nil"), w.index("state.lastArcWall = nil"))'''),
("juice character added clears look and rebinds through watch", "juice_respawn", '''        m = block(j, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving:Connect")
        self.assertIn("releaseTool()", m)
        self.assertIn("clearLook()", m)
        self.assertIn("watchCharacter(character)", m)
        self.assertLess(m.index("clearLook()"), m.index("watchCharacter(character)"))'''),
("juice teleport reset clears look and last arc wall", "juice_teleport", '''        r = block(j, 'character:GetAttributeChangedSignal("HG_PickSwingReset")', 'character:GetAttributeChangedSignal("HG_SwingFrameNow")')
        self.assertIn("state.lastSwingWall = nil", r)
        self.assertIn("state.lastArcWall = nil", r)
        self.assertIn("clearLook()", r)
        cl = nblock(j, "local function clearLook")
        self.assertIn("state.lastArcWall = nil", cl)
        self.assertIn("state.swingSlashDone = false", cl)'''),
("tier swap while riding keeps suspended and new tier key", "ride_swap", '''        a = block(c, "st.suspended = ridingNow(character)", "ensureBound()")
        self.assertIn("st.suspended = ridingNow(character)", a)
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', a)
        self.assertIn("setSuspendedAttrs(character, tool)", a)
        r = nblock(c, "local function ridingNow")
        self.assertIn("HG_Riding", r)
        self.assertIn("HG_Ride", r)
        self.assertIn("rideValue(player:GetAttribute", r)'''),
("tier swap while card or talk prompt open keeps suspended attrs", "prompt_swap", '''        s = nblock(c, "local function promptOpenNow")
        for key in ["HG_RevealCardOpen", "HG_TalkBox", "TalkOpen"]:
            self.assertIn(key, s)
        sf = nblock(c, "local function suspendedFor")
        self.assertIn('return "prompt"', sf)
        a = block(c, "st.suspended = ridingNow(character)", "ensureBound()")
        self.assertIn("if promptOpenNow() then", a)
        self.assertIn("setSuspendedAttrs(character, tool)", a)
        self.assertNotIn("applyCarry", a)'''),
("juice tier swap clears look and keeps prompt or ride silence", "juice_swap", '''        bt = nblock(j, "local function bindTool")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bt)
        self.assertIn("clearLook()", bt)
        self.assertIn("state.tierKey = tierKeyOf(tool)", bt)
        sr = nblock(j, "local function suspendedReasonNow")
        self.assertIn("rideValue", sr)
        self.assertIn("promptOpenNow()", sr)'''),
("juice profile fallback keeps glow tier across respawn and rejoin", "glow_profile", '''        p = nblock(j, "local function profileNow")
        self.assertIn("tierKeyInHand()", p)
        self.assertIn("Juice.PROFILES[key]", p)
        self.assertIn("return Juice.profile(pickNow()) or Juice.PROFILES.wood", p)
        m = block(j, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving:Connect")
        self.assertIn("watchCharacter(character)", m)
        self.assertNotIn("tierKey = nil", m)'''),
("physical break toast comes after collapse and break sound and before break impact", "physical_toast", '''        p = txt(PHYS)
        hit = p[p.index("if hits >= needed then"):p.index("-- PASS 335")]
        self.assertLess(hit.index("collapse(seam, tier, rank)"), hit.index("breakSound(seam, tier)"))
        self.assertLess(hit.index("breakSound(seam, tier)"), hit.index("popCore(seam, player, tier)"))
        self.assertLess(hit.index("popCore(seam, player, tier)"), hit.index("fx:FireClient(player, face, tier, tool.trail, true)"))
        pop = block(p, "local function popCore", "function PhysicalMining.looseCore")
        self.assertLess(pop.index("spawnCore("), pop.index('pcall(Save.toast, player, "Found a "'))
        self.assertLess(pop.index('pcall(Save.toast, player, "Found a "'), pop.index("pop:FireAllClients"))
        self.assertIn("breaking", p)'''),
("prompt break toast is sent before spent is set outside lane finding", "prompt_toast", '''        m = code(MINE)
        op = block(m, "local function onPrompt", "local function seamModels")
        self.assertLess(op.index("reward(player, model, quiet)"), op.index("setSpent(model, true)"))
        rw = block(m, "local function reward(player, model, quiet)", "local function setSpent")
        self.assertIn("Save.toast(player, 'Found a ' .. core.label)", rw)
        self.assertLess(rw.index("Save.toast(player, 'Found a '"), rw.index("Save.save(player)"))
        self.assertNotIn("FEEL_PASS_96", m)'''),
("hud toast reads toast at stamp and juice rare banner still reads core pop", "toast_hud", '''        h, s, jc = txt(HUD), txt(SAVE), txt(CLIENT)
        self.assertIn("BETA_ToastAt", h)
        self.assertIn("BETA_Toast", h)
        self.assertLess(s.index("player:SetAttribute('BETA_Toast',"), s.index("player:SetAttribute('BETA_ToastAt',"))
        self.assertIn('"CorePop"', jc)
        self.assertIn("showBanner", jc)
        self.assertNotIn("BETA_Toast", j)'''),
("forge pattern and scope guards hold after pass 96", "guards", '''        jt = txt(CLIENT)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertIn("nextSwingAt", code(MINE_CLIENT))
        self.assertIn("hasPickaxe", txt(PHYS))
        self.assertNotIn("Right Shoulder.Transform", c)
        self.assertNotIn('SetAttribute("MineStr"', c)
        self.assertNotIn('SetAttribute("Spent"', c)
        self.assertNotIn('SetAttribute("Hits"', c)
        self.assertNotIn("FEEL_PASS_96", txt(PHYS))
        self.assertNotIn("FEEL_PASS_96", txt(MINE))
        self.assertNotIn("FEEL_PASS_96", code(MINE_CLIENT))'''),
]
assert len(tests)==20, len(tests)
for i,(title,slug,body) in enumerate(tests,1):
    (OUT / f"test_pickaxe_feel_pass96_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
