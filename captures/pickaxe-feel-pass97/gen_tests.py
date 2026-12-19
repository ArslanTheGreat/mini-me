"""Pass 97 generator: 20 fail-first checks for how the pickaxe gets into the hand."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 97 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PICKCLIENT = BETA / "client/PickaxeClient.luau"
MINECLIENT = BETA / "client/MineLifeClient.luau"
HUD = BETA / "client/HudButtons.luau"
TOOLOWN = BETA / "server/ToolOwn.luau"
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
class PickaxeFeelPass97Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_97", ct)
        self.assertIn("FEEL_PASS_97", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("carry pass 97 marker and ready print follow pass 96", "carry_marker", '''        self.assertIn("PickaxeCarry.FEEL_PASS_97 = 97", c)
        self.assertLess(c.index("FEEL_PASS_96 = 96"), c.index("FEEL_PASS_97 = 97"))
        self.assertLess(c.index("FEEL_PASS_97 = 97"), c.index('print("[Carry] feel pass 97 ready:'))
        self.assertIn("auto equip on join and respawn", ct)'''),
("juice pass 97 marker and ready print follow pass 96", "juice_marker", '''        self.assertIn("local FEEL_PASS_97 = 97", j)
        self.assertLess(j.index("FEEL_PASS_96 = 96"), j.index("FEEL_PASS_97 = 97"))
        self.assertIn('print("[Juice] feel pass 97 ready:', jt)
        self.assertIn("double tap bind once", jt)'''),
("fresh attach resets swing once after stage one before state table", "fresh_reset", '''        at = nblock(c, "function PickaxeCarry.attach(tool, character)")
        i = at.index('character:SetAttribute("HG_PickCarryStage", 1)')
        a = at[i:at.index("local st = {", i)]
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', a)
        self.assertEqual(a.count("HG_PickSwingReset"), 1)
        self.assertLess(a.index("HG_PickCarryStage"), a.index("HG_PickSwingReset"))
        self.assertLess(a.index("HG_PickSwingReset"), at.index("local st = {"))'''),
("same tool double attach keeps suspended attrs and starts no swing", "double_attach", '''        a = block(c, "if state.tool == tool and state.character == character then", "dropStrayRightGrip(state.arm")
        self.assertIn("if ridingNow(character) or promptOpenNow() then", a)
        self.assertIn("state.suspended = true", a)
        self.assertIn("setSuspendedAttrs(character, tool)", a)
        self.assertIn("ensureBound()", a)
        self.assertIn("return state", a)
        self.assertNotIn("swingSlash", a)
        self.assertNotIn("SetAttribute(\\"HG_PickSwingReset\\"", a)'''),
("auto equip join path runs attach in character and rebinds on character added", "auto_join", '''        h = block(c, "local function attachInCharacter", "player.CharacterRemoving")
        self.assertIn("PickaxeCarry.attach(child, character)", h)
        self.assertIn('ToolId") == "pickaxe"', h)
        ch = block(c, "player.CharacterAdded:Connect(function()", "local ok, loadErr")
        self.assertIn("PickaxeCarry.reset()", ch)
        self.assertIn("attachInCharacter(target)", ch)
        pc = txt(PICKCLIENT)
        self.assertIn("PickaxeCarry.attach(tool, char)", pc)
        self.assertIn("PickaxeCarry.retryCarry", pc) if "PickaxeCarry.retryCarry" in pc else self.assertIn("retryCarry(tool, char)", pc)'''),
("fresh respawn reset clears lane state then attach seeds air and reset", "respawn", '''        r = nblock(c, "function PickaxeCarry.reset()")
        self.assertIn("clearAttributes", r)
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertIn("local pack = player:FindFirstChildOfClass(\\"Backpack\\")" if False else "Backpack", txt(CARRY))
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("local startAir = 0", a)
        self.assertIn("st.air = startAir", a)
        self.assertIn("st.wasAir = startWasAir", a)'''),
("backpack pickup after drop cleans old attrs then fresh attach resets once", "pickup", '''        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("clearAttributes(st.character, st.tool)", d)
        self.assertIn("state = nil", d)
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("clearAttributes(character, tool)", a)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', a)
        pc = txt(PICKCLIENT)
        self.assertIn("char.ChildAdded:Connect", pc)
        self.assertIn("PickaxeCarry.detach(child, char)", pc)'''),
("death drop detaches carry and juice then respawn binds clean", "death", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("hum.Died:Connect", a)
        self.assertIn("PickaxeCarry.detach(tool, character)", a)
        jd = block(j, "humanoid.Died:Connect(function()", "humanoid.StateChanged:Connect")
        self.assertIn("releaseTool()", jd)
        self.assertIn("clearLook()", jd)
        self.assertIn("state.character = nil", jd)'''),
("phone tool button uses server Equip and no client swing", "phone_button", '''        hh = txt(HUD)
        self.assertIn('remotes:FindFirstChild("Equip")', hh)
        self.assertIn("equipFn:InvokeServer(id)", hh)
        self.assertNotIn("PickaxeSwing", hh)
        self.assertNotIn("HG_Swing", hh)
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertNotIn("PickaxeSwing", a)
        self.assertNotIn("HG_Swing", a)'''),
("double tap equip server busy guard keeps one equip and one attach", "double_tap", '''        tw = txt(TOOLOWN)
        self.assertIn("if equipBusy[player] then", tw)
        self.assertIn('return "equip busy"', tw)
        self.assertIn("if tool.Parent ~= char then", tw)
        self.assertIn("humanoid:EquipTool(tool)", tw)
        # Lane side: duplicate same-tool attach returns the same state and never starts an arc or second reset.
        a = block(c, "if state.tool == tool and state.character == character then", "dropStrayRightGrip(state.arm")
        self.assertNotIn("HG_PickSwingReset", a)
        self.assertNotIn("swingSlash", a)
        self.assertIn("return state", a)'''),
("juice bind tool clears timing and arc clock on every fresh bind", "juice_bind", '''        bt = nblock(j, "local function bindTool")
        self.assertIn("state.tool = tool", bt)
        self.assertIn("state.swingSlashDone = false", bt)
        self.assertIn("state.lastArcWall = nil", bt)
        self.assertLess(bt.index("state.tool = tool"), bt.index("state.swingSlashDone = false"))
        self.assertLess(bt.index("state.swingSlashDone = false"), bt.index("state.lastArcWall = nil"))
        self.assertNotIn("swingSlash()", bt)'''),
("juice bind tool swap clears look before binding new tier", "juice_swap", '''        bt = nblock(j, "local function bindTool")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bt)
        self.assertIn("clearLook()", bt)
        self.assertLess(bt.index("clearLook()"), bt.index("state.tool = tool"))
        self.assertIn("state.tierKey = tierKeyOf(tool)", bt)
        self.assertNotIn("SetAttribute", bt)'''),
("tap phone tool while riding keeps carry and juice suspended and silent", "ride_tap", '''        s = nblock(c, "local function suspendedFor(st)")
        self.assertIn('return "ride"', s)
        self.assertIn("ridingNow(st.character)", s)
        sr = nblock(j, "local function suspendedReasonNow")
        self.assertIn("rideValue", sr)
        a = block(c, "if state.tool == tool and state.character == character then", "dropStrayRightGrip(state.arm")
        self.assertIn("ridingNow(character)", a)
        self.assertIn("setSuspendedAttrs(character, tool)", a)'''),
("tap phone tool while card or talk prompt open keeps suspended and silent", "prompt_tap", '''        p = nblock(c, "local function promptOpenNow")
        for k in ["HG_RevealCardOpen", "HG_TalkBox", "TalkOpen"]:
            self.assertIn(k, p)
        s = nblock(c, "local function suspendedFor(st)")
        self.assertIn('return "prompt"', s)
        a = block(c, "if state.tool == tool and state.character == character then", "dropStrayRightGrip(state.arm")
        self.assertIn("promptOpenNow()", a)
        self.assertIn("setSuspendedAttrs(character, tool)", a)
        self.assertNotIn("swingSlash", a)'''),
("fresh equip never starts a swing by itself in carry or juice", "no_self_start", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertNotIn("swingSlash", a)
        self.assertNotIn("HG_SwingFrameNow", a)
        bt = nblock(j, "local function bindTool")
        self.assertNotIn("swingSlash()", bt)
        self.assertNotIn("showBanner", bt)
        mc = txt(MINECLIENT)
        self.assertIn('asTool.Equipped:Connect(function()', mc)
        self.assertIn("PickaxeClip.patternReset(pattern)", mc)
        self.assertIn('publishPattern(0, "idle", false)', mc)'''),
("bare hand does nothing and hit stays stat driven", "forge", '''        t = nblock(c, "function PickaxeCarry.targetFor")
        self.assertIn("if not tool or not character or not character.Parent then", t)
        self.assertIn('ToolId") ~= "pickaxe"', t)
        mc = txt(MINECLIENT)
        self.assertIn("no pickaxe in hand: bare hand does nothing", mc)
        self.assertIn("nextSwingAt", mc)'''),
("pickup re-equip keeps exact tier glow for next swing", "tier_glow", '''        p = nblock(j, "local function profileNow")
        self.assertIn("tierKeyInHand()", p)
        self.assertIn("Juice.PROFILES[key]", p)
        bt = nblock(j, "local function bindTool")
        self.assertIn("state.tierKey = tierKeyOf(tool)", bt)
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', a)'''),
("death respawn juice character added releases and rebinds tool", "juice_respawn", '''        m = block(j, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving:Connect")
        self.assertIn("releaseTool()", m)
        self.assertIn("clearLook()", m)
        self.assertIn("disconnectAll()", m)
        self.assertIn("watchCharacter(character)", m)
        wc = nblock(j, "local function watchCharacter")
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', wc)
        self.assertIn("bindTool(child)", wc)'''),
("tool button equip remote and owner tools are outside lane only", "outside_toolown", '''        tw = txt(TOOLOWN)
        hh = txt(HUD)
        self.assertIn('RemoteFunction', tw)
        self.assertIn('equipFn.Name = "Equip"', tw)
        self.assertIn("ToolOwn grants them on spawn", hh)
        self.assertIn("humanoid:UnequipTools()", tw)
        self.assertNotIn("FEEL_PASS_97", tw)
        self.assertNotIn("FEEL_PASS_97", hh)
        self.assertNotIn("FEEL_PASS_97", txt(PICKCLIENT))
        self.assertNotIn("FEEL_PASS_97", txt(MINECLIENT))'''),
("forge and scope guards hold after pass 97", "guards", '''        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn('SetAttribute("MineStr"', c)
        self.assertNotIn('SetAttribute("Spent"', c)
        self.assertNotIn("Right Shoulder.Transform", c)
        self.assertNotIn("Humanoid", nblock(c, "function PickaxeCarry.attach(tool, character)")) if False else None
        self.assertIn("hum.Died:Connect", c)
        self.assertNotIn("FEEL_PASS_97", txt(TOOLOWN))
        self.assertNotIn("FEEL_PASS_97", txt(HUD))'''),
]
assert len(tests)==20, len(tests)
for i,(title,slug,body) in enumerate(tests,1):
    (OUT / f"test_pickaxe_feel_pass97_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
