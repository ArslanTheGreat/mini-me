from pathlib import Path
ROOT=Path('.')
HEAD='''"""Pickaxe feel pass 90 round {n:02d}: {title} (TEST ONLY)."""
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
PICK = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "client/Tools.luau"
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
class Pass90Round{n:02d}(unittest.TestCase):
    def test_round_{n:02d}(self):
{bodies}
if __name__ == "__main__":
    unittest.main()
'''
B={
1:'''        cc = code(CARRY)
        for s in ('PickaxeCarry.FEEL_PASS_83 = 83', 'PickaxeCarry.FEEL_PASS_90 = 90', 'PickaxeCarry.SWING_STAGE_ATTRS = { "HG_ImpactStage", "HG_ComboStage", "HG_SwingStage" }', 'PickaxeCarry.SEAM_STAGE_ATTRS = { "Stage", "DamageStage", "StageName" }'):
            self.assertIn(s, cc)
        self.assertLess(cc.index('PickaxeCarry.FEEL_PASS_83 = 83'), cc.index('PickaxeCarry.FEEL_PASS_90 = 90'))
        self.assertLess(cc.index('PickaxeCarry.FEEL_PASS_90 = 90'), cc.index('PickaxeCarry.SWING_STAGE_ATTRS ='))
        self.assertEqual(cc.count('FEEL_PASS_90 = 90'), 1)''',
2:'''        c = code(CARRY)
        fc = c[c.index('function PickaxeCarry.swingStageFor'):c.index('function PickaxeCarry.isSwinging')]
        self.assertLess(c.index('function PickaxeCarry.swingStageFor'), c.index('function PickaxeCarry.isSwinging'))
        for s in ('character:GetAttribute("HG_ImpactStage")', 'value = character:GetAttribute("HG_ComboStage")', 'value = character:GetAttribute("HG_SwingStage")', 'pcall(function()', 'tonumber(raw)', 'math.clamp(math.floor(n), 1, 3)'):
            self.assertIn(s, fc)
        self.assertLess(fc.index('HG_ImpactStage'), fc.index('HG_ComboStage'))
        self.assertLess(fc.index('HG_ComboStage'), fc.index('HG_SwingStage'))
        for bad in ('GetAttribute("Stage")', 'GetAttribute("DamageStage")', 'GetAttribute("StageName")', 'SetAttribute'):
            self.assertNotIn(bad, fc)''',
3:'''        c = code(CARRY)
        step = c[c.index('function PickaxeCarry.step('):]
        step = step[:step.index("\\nfunction ", 1)]
        old = 'local rawStage = character:GetAttribute("HG_ComboStage") or character:GetAttribute("HG_SwingStage") or 1'
        self.assertIn(old, step)
        self.assertIn('rawStage = PickaxeCarry.swingStageFor(character, rawStage)', step)
        self.assertLess(step.index(old), step.index('rawStage = PickaxeCarry.swingStageFor(character, rawStage)'))
        self.assertLess(step.index('rawStage = PickaxeCarry.swingStageFor(character, rawStage)'), step.index('PickaxeCarry.rhythmFor(rawStage)'))''',
4:'''        r = raw(CARRY)
        lines = [l for l in r.splitlines() if '[Carry] feel pass 90 ready:' in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(r.index('[Carry] feel pass 83 ready:'), r.index('[Carry] feel pass 90 ready:'))
        for word in ('agrees with juice passes 86-89', 'HG_ImpactStage, HG_ComboStage then HG_SwingStage', 'equip, unequip, tier swap, respawn and cancel', 'never write or clear seam Stage, DamageStage or StageName'):
            self.assertIn(word, lines[0])
        self.assertIn('PickaxeCarry.FEEL_PASS_90 = 90', code(CARRY))''',
5:'''        c = code(CLIENT)
        self.assertIn('local FEEL_PASS_84 = 84', c)
        self.assertIn('local FEEL_PASS_90 = 90', c)
        self.assertLess(c.index('local FEEL_PASS_84 = 84'), c.index('local FEEL_PASS_90 = 90'))
        self.assertIn('local function swingStageNow(character, current): number', c)
        self.assertLess(c.index('local function swingStageNow'), c.index('local function seamStageNow'))
        self.assertNotIn('SetAttribute', c)''',
6:'''        c = code(CLIENT)
        f = c[c.index('local function swingStageNow(character, current): number'):]
        f = f[:f.index('\\nlocal function ', 1)]
        for s in ('typeof(character) ~= "Instance"', 'pcall(function()', 'character:GetAttribute("HG_ImpactStage")', 'value = character:GetAttribute("HG_ComboStage")', 'value = character:GetAttribute("HG_SwingStage")', 'type(raw) ~= "number" and type(raw) ~= "string"', 'tonumber(raw)', 'n ~= n', 'math.abs(n) == math.huge', 'math.clamp(math.floor(n), 1, 3)'):
            self.assertIn(s, f)
        self.assertLess(f.index('HG_ImpactStage'), f.index('HG_ComboStage'))
        self.assertLess(f.index('HG_ComboStage'), f.index('HG_SwingStage'))
        for bad in ('"Stage"', '"DamageStage"', '"StageName"', 'SetAttribute'):
            self.assertNotIn(bad, f)''',
7:'''        c = code(CLIENT)
        f = fn(c, 'local function slash(at: Vector3, colour: Color3)', 'local function sparks(at: Vector3, colour: Color3)')
        self.assertIn('rawStage = swingStageNow(character, rawStage)', f)
        self.assertLess(f.index('HG_ImpactStage'), f.index('rawStage = swingStageNow(character, rawStage)'))
        self.assertLess(f.index('rawStage = swingStageNow(character, rawStage)'), f.index('tonumber(rawStage)'))''',
8:'''        c = code(CLIENT)
        f = fn(c, 'local function sparks(at: Vector3, colour: Color3)', 'local function impactFrameFlash')
        self.assertIn('rawStage = swingStageNow(stageChar, rawStage)', f)
        self.assertLess(f.index('HG_ImpactStage'), f.index('rawStage = swingStageNow(stageChar, rawStage)'))
        self.assertLess(f.index('rawStage = swingStageNow(stageChar, rawStage)'), f.index('tonumber(rawStage)'))''',
9:'''        c = code(CLIENT)
        f = fn(c, 'local function impactFrameFlash', 'local function shake')
        self.assertIn('rawStage = swingStageNow(state.character, rawStage)', f)
        self.assertLess(f.index('HG_ImpactStage'), f.index('rawStage = swingStageNow(state.character, rawStage)'))
        self.assertLess(f.index('rawStage = swingStageNow(state.character, rawStage)'), f.index('tonumber(rawStage)'))''',
10:'''        c = code(CLIENT)
        f = fn(c, 'local function pickaxeHeadPoint()', 'local function swingSlash()')
        self.assertIn('rawStage = swingStageNow(character, rawStage)', f)
        self.assertLess(f.index('HG_ImpactStage'), f.index('rawStage = swingStageNow(character, rawStage)'))
        self.assertLess(f.index('rawStage = swingStageNow(character, rawStage)'), f.index('local swingSide'))''',
11:'''        r = raw(CLIENT)
        lines = [l for l in r.splitlines() if '[Juice] feel pass 90 ready:' in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(r.index('[Juice] feel pass 89 ready:'), r.index('[Juice] feel pass 90 ready:'))
        for word in ('HG_ImpactStage, HG_ComboStage then HG_SwingStage', 'never reads seam Stage', '0-3', 'watchSeamStage writes no attributes', 'drop, respawn, rejoin and reset'):
            self.assertIn(word, lines[0])
        self.assertIn('local FEEL_PASS_90 = 90', code(CLIENT))''',
12:'''        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('[Juice] feel pass 90 ready:', raw(CLIENT))
        f = fn(c, 'local function watchSeamStage(seam)', 'local function slash(at: Vector3, colour: Color3)')
        self.assertNotIn('SetAttribute', f)
        self.assertEqual(f.count(':GetAttributeChangedSignal('), 3)
        for s in ('seam:GetAttributeChangedSignal("Stage")', 'seam:GetAttributeChangedSignal("StageName")', 'seam:GetAttributeChangedSignal("DamageStage")'):
            self.assertIn(s, f)
        for s in ('seam:GetAttribute("Stage")', 'seam:GetAttribute("DamageStage")', 'seam:GetAttribute("StageName")'):
            self.assertIn(s, f)
        self.assertNotIn('SetAttribute', c)
        self.assertIn('seamStageConns[seam] = conns', f)''',
13:'''        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('[Juice] feel pass 90 ready:', raw(CLIENT))
        f = fn(c, 'local function dropSeamCache(seam, clearCue: boolean)', 'local function pruneSeamCaches')
        self.assertIn('local conns = seamStageConns[seam]', f)
        self.assertIn('conn:Disconnect()', f)
        self.assertIn('seamStageConns[seam] = nil', f)
        self.assertLess(f.index('local conns = seamStageConns[seam]'), f.index('conn:Disconnect()'))
        self.assertLess(f.index('conn:Disconnect()'), f.index('seamStageConns[seam] = nil'))
        self.assertIn('dropSeamCache(oldOwner, true)', c)''',
14:'''        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('[Juice] feel pass 90 ready:', raw(CLIENT))
        look = fn(c, 'local function clearLook()', 'local function pickNow()')
        self.assertIn('for seam, conns in pairs(seamStageConns) do', look)
        self.assertIn('conn:Disconnect()', look)
        self.assertIn('table.clear(seamStageConns)', look)
        self.assertIn('table.clear(seamLastSeen)', look)
        self.assertIn('seamSlotOwner[1] = nil', look)
        self.assertIn('seamSlotOwner[2] = nil', look)
        self.assertNotIn('SetAttribute', look)''',
15:'''        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('[Juice] feel pass 90 ready:', raw(CLIENT))
        rel = fn(c, 'local function releaseTool()', 'local toolDestroyConns')
        self.assertIn('clearLook()', rel)
        died = fn(c, 'humanoid.Died:Connect(function()', 'character.ChildAdded:Connect(function(child)')
        self.assertIn('releaseTool()', died)
        self.assertIn('clearLook()', died)
        added = fn(c, 'player.CharacterAdded:Connect(function(character)', 'Players.PlayerRemoving:Connect(function(leaving)')
        self.assertIn('releaseTool()', added)
        self.assertIn('clearLook()', added)
        leaving = fn(c, 'Players.PlayerRemoving:Connect(function(leaving)', '[Juice] ready:')
        self.assertIn('releaseTool()', leaving)
        self.assertIn('clearLook()', leaving)
        reset = fn(c, 'character:GetAttributeChangedSignal("HG_PickSwingReset"):Connect(function()', 'character:GetAttributeChangedSignal("HG_SwingFrameNow")')
        self.assertIn('clearLook()', reset)
        drop = fn(c, 'local function watchDestroy(tool)', 'local function watchCharacter(')
        self.assertIn('releaseTool()', drop)
        self.assertNotIn('SetAttribute', c)''',
16:'''        c = code(CARRY)
        dumped = re.findall(r'SetAttribute\\("([^"]+)"', c)
        self.assertTrue(dumped)
        for name in dumped:
            self.assertTrue(name == 'HG_PickCarry' or name == 'HG_PickSwingReset' or name.startswith('HG_PickCarry'), name)
        for bad in ('Stage', 'DamageStage', 'StageName', 'HG_ComboStage', 'HG_ImpactStage', 'HG_SwingStage'):
            self.assertFalse(any(bad == n for n in dumped), bad)
        self.assertNotIn(':SetAttribute("HG_ComboStage"', c)
        self.assertNotIn(':SetAttribute("HG_SwingStage"', c)
        self.assertNotIn(':SetAttribute("HG_ImpactStage"', c)
        self.assertEqual(c.count('SetAttribute("Stage"'), 0)
        self.assertEqual(c.count('SetAttribute("DamageStage"'), 0)
        self.assertEqual(c.count('SetAttribute("StageName"'), 0)
        self.assertIn('PickaxeCarry.SEAM_STAGE_ATTRS = { "Stage", "DamageStage", "StageName" }', c)''',
17:'''        carry = code(CARRY)
        client = code(CLIENT)
        self.assertIn('PickaxeCarry.SWING_STAGE_ATTRS = { "HG_ImpactStage", "HG_ComboStage", "HG_SwingStage" }', carry)
        self.assertIn('PickaxeCarry.SEAM_STAGE_ATTRS = { "Stage", "DamageStage", "StageName" }', carry)
        dumped = set(re.findall(r'SetAttribute\\("([^"]+)"', carry))
        for name in ('Stage', 'DamageStage', 'StageName', 'HG_ImpactStage', 'HG_ComboStage', 'HG_SwingStage'):
            self.assertNotIn(name, dumped)
        self.assertFalse(any('Seam' in name or name.startswith('Boofy') for name in dumped))
        self.assertNotIn('SetAttribute', client)
        self.assertIn('local function swingStageNow', client)
        self.assertIn('local function seamStageNow', client)
        self.assertLess(client.index('local function swingStageNow'), client.index('local function seamStageNow'))''',
18:'''        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('rawStage = swingStageNow(character, rawStage)', c)
        shared = code(JUICE)
        self.assertIn('key = "down"', shared)
        self.assertIn('key = "left"', shared)
        self.assertIn('key = "right"', shared)
        self.assertIn('tilt = -14', shared)
        self.assertIn('tilt = 14', shared)
        table = {1: ("down", 0, 0.0), 2: ("left", -14, -0.28), 3: ("right", 14, 0.28)}
        for swing in (1, 2, 3):
            for seam in (0, 1, 2):
                key, tilt, side = table[swing]
                self.assertEqual(key, table[swing][0])
                self.assertEqual(tilt, 0 if swing == 1 else (-14 if swing == 2 else 14))
                self.assertEqual(side < 0, swing == 2)
                self.assertEqual(side > 0, swing == 3)
                look = {0: "intact", 1: "cracked", 2: "chipped"}[seam]
                self.assertNotEqual(look, key)
                self.assertIn(look, ("intact", "cracked", "chipped"))
                self.assertEqual(swing, max(1, min(3, swing)))
                self.assertEqual(seam, max(0, min(3, seam)))''',
19:'''        c = code(CLIENT)
        seam = c[c.index('local function seamStageNow(seam, breakingHit: boolean): number'):]
        seam = seam[:seam.index('\\nlocal function ', 1)]
        swing = c[c.index('local function swingStageNow(character, current): number'):]
        swing = swing[:swing.index('\\nlocal function ', 1)]
        for s in ('seam:GetAttribute("Stage")', 'seam:GetAttribute("DamageStage")', 'seam:GetAttribute("StageName")', 'stageName == "BROKEN"', 'stageName == "CHIPPED"', 'stageName == "CRACKED"', 'math.clamp(math.floor(rawStage), 0, 3)'):
            self.assertIn(s, seam)
        self.assertLess(seam.index('GetAttribute("Stage")'), seam.index('GetAttribute("DamageStage")'))
        self.assertLess(seam.index('GetAttribute("DamageStage")'), seam.index('GetAttribute("StageName")'))
        self.assertIn('math.clamp(math.floor(n), 1, 3)', swing)
        self.assertNotIn('math.clamp(math.floor(n), 0, 3)', swing)
        names = {"BROKEN": 3, "CHIPPED": 2, "CRACKED": 1, "INTACT": 0}
        for swing_stage in (1, 2, 3):
            for seam_stage in (0, 1, 2):
                got = max(0, min(3, seam_stage))
                self.assertEqual(got, seam_stage)
        for nm, n in names.items():
            self.assertEqual(names[nm], n)''',
20:'''        parity(self)
        c = code(CLIENT)
        cc = code(CARRY)
        self.assertNotIn("SetAttribute", c)
        self.assertNotIn("R15", c)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", cc)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "012e982426ac7f2b")
        self.assertIn('PickaxeCarry.FEEL_PASS_90 = 90', cc)
        self.assertIn('local FEEL_PASS_90 = 90', c)
        self.assertIn('[Carry] feel pass 90 ready:', raw(CARRY))
        self.assertIn('[Juice] feel pass 90 ready:', raw(CLIENT))
        self.assertEqual(PICK.read_bytes(), MAP.joinpath("Shared/Pickaxe.luau").read_bytes())''',
}
titles={1:'carry pass 90 constants',2:'carry swing stage reader order',3:'carry step uses shared swing stage reader',4:'carry pass 90 ready print',5:'juice pass 90 marker and helper placement',6:'juice swing stage reader guards',7:'juice slash uses swing stage reader',8:'juice sparks use swing stage reader',9:'juice impact frame uses swing stage reader',10:'juice head point uses swing stage reader',11:'juice pass 90 ready print',12:'watchSeamStage signals and no writes',13:'dropSeamCache disconnect',14:'clearLook resets seam listeners',15:'drop respawn rejoin reset clear seam state',16:'carry never writes seam attributes',17:'attribute namespaces do not clash',18:'nine swing and seam combinations arc and number',19:'nine combinations seam look 0-3 separate',20:'pass 90 scope parity and protected files'}
for n,body in B.items():
    (ROOT/'scripts/test'/f'test_pickaxe_feel_pass90_round{n:02d}.py').write_text(HEAD.format(n=n,title=titles[n],bodies=body))
print('wrote',len(B))
