"""Pass 99 generator: 20 fail-first checks for mid-swing unequip, tier fallback, rejoin load and the target 1 line check."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 99 round {n:02d}: {title} (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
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
class PickaxeFeelPass99Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
tests = [
("target 1 line 5521 check negative and valid unbound expression stays", "target1", '''        self.assertNotIn('else "unbound" end', jt)
        self.assertEqual(jt.count('"unbound"'), 1)
        self.assertIn('if hitSoundRoot ~= nil then "bound" else "unbound"', jt)
        self.assertIn("Pickaxe feel pass 99", ct)
        self.assertIn("Pickaxe feel pass 99", jt)'''),
("carry pass 99 marker and ready print follow pass 98", "carry_marker", '''        self.assertIn("PickaxeCarry.FEEL_PASS_99 = 99", c)
        self.assertLess(c.index("FEEL_PASS_98 = 98"), c.index("FEEL_PASS_99 = 99"))
        self.assertIn('print("[Carry] feel pass 99 ready:', ct)
        self.assertIn("mid-swing unequip or disable resets carry look once", ct)
        self.assertIn("local FEEL_PASS_99 = 99", c)'''),
("carry step removal writes swing reset once when tool leaves mid swing", "carry_unequip", '''        s = block(c, "if not character.Parent or tool.Parent ~= character then", "if tool.Enabled == false then")
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", s)
        self.assertIn("writeMidSwingReset(character, wasSwing)", s)
        self.assertEqual(s.count("writeMidSwingReset(character, wasSwing)"), 1)
        h = block(c, "local function writeMidSwingReset", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', h)
        self.assertIn("restore(st)", s)
        self.assertIn("clearAttributes(character, tool)", s)
        self.assertIn("state = nil", s)
        self.assertIn("Pickaxe feel pass 99", ct)'''),
("carry disabled tool mid swing resets once and clears attributes", "carry_disabled", '''        s = c[c.index("if tool.Enabled == false then", c.index("function PickaxeCarry.step(dt)")):c.index("noteTierChange(st, character, tool, tierKeyFor(tool))")]
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", s)
        self.assertIn("writeMidSwingReset(character, wasSwing)", s)
        self.assertEqual(s.count("writeMidSwingReset(character, wasSwing)"), 1)
        h = block(c, "local function writeMidSwingReset", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', h)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", s)
        self.assertIn("clearAttributes(character, tool)", s)'''),
("carry detach mid swing still resets once and clears state", "carry_detach", '''        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)", d)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", d)
        self.assertIn("restore(st)", d)
        self.assertIn('if wasSwing then', d)
        self.assertIn('st.character:SetAttribute("HG_PickSwingReset", os.clock())', d)
        self.assertIn("state = nil", d)
        self.assertIn("Pickaxe feel pass 99", ct)'''),
("carry missing tier falls back wood and reports once without error", "carry_fallback", '''        h = block(c, "local function tierKeyFor(tool)", "local function noteTierChange")
        self.assertIn('local raw = tool:GetAttribute("Tier")', h)
        self.assertIn('if type(raw) ~= "string" then', h)
        self.assertIn('raw = "wood"', h)
        self.assertIn('if raw ~= nil then', h)
        self.assertIn('return "wood"', h)
        self.assertEqual(h.count("return nil"), 4)
        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn("if st.tierKey == tierNow then", nt)
        self.assertLess(nt.index("if st.tierKey == tierNow then"), nt.index('character:SetAttribute("HG_PickCarryTier", tierNow)'))
        self.assertEqual(nt.count("HG_PickSwingReset"), 1)'''),
("carry attach reports fallback tier and same tool report does not repeat", "carry_report", '''        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))', a)
        self.assertIn("tierKey = tierKeyFor(tool)", a)
        same = block(c, "if state.tool == tool and state.character == character then", "return state")
        self.assertIn("noteTierChange(state, character, tool, tierKeyFor(tool))", same)
        s = block(c, "function PickaxeCarry.step(dt)", "HG_PickCarryPhone")
        self.assertIn("noteTierChange(st, character, tool, tierKeyFor(tool))", s)
        self.assertLess(s.index("noteTierChange"), s.index("local joint = resolve(st)"))'''),
("carry join or rejoin load resets leftover lean and carry flags before attach", "carry_load", '''        load = block(c, 'PickaxeCarry.reset()\\nlocal ok, loadErr = pcall', "if not ok then\\n\\twarn(\\"[Pick] carry attach failed")
        self.assertLess(c.index("PickaxeCarry.reset()\\nlocal ok, loadErr = pcall"), c.index("attachInCharacter(char)"))
        self.assertIn("local ok, loadErr = pcall(function()", load)
        r = block(c, "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn("restore(st)", r)
        self.assertIn("clearAttributes(st.character, st.tool)", r)
        self.assertIn("clearAttributes(current, nil)", r)
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertIn("Pickaxe feel pass 99", ct)'''),
("juice pass 99 marker and ready print follow pass 98", "juice_marker", '''        self.assertIn("local FEEL_PASS_99 = 99", j)
        self.assertLess(j.index("FEEL_PASS_98 = 98"), j.index("FEEL_PASS_99 = 99"))
        self.assertIn('print("[Juice] feel pass 99 ready:', jt)
        self.assertIn("put away mid-swing silences juice", jt)'''),
("juice missing or unknown tier key falls back wood and bare hand stays nil", "juice_fallback", '''        h = block(j, "local function tierKeyOf(tool)", "local function tierKeyInHand()")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', h)
        self.assertIn("return nil", h[h.index("local function tierKeyOf(tool)"):h.index("local raw"):])
        self.assertIn('if type(raw) ~= "string" then', h)
        self.assertIn('raw = "wood"', h)
        self.assertIn('if raw ~= nil then', h)
        self.assertIn('return "wood"', h)
        self.assertTrue(h.rstrip().endswith("return nil\\nend"))
        self.assertIn('if tierKeyInHand() == nil then', nblock(j, "local function swingSlash"))'''),
("juice wood profile fallback and pickNow exact mapping stay intact", "juice_profile", '''        p = block(j, "local function profileNow()", "local function isDarkTier")
        self.assertIn("local key = tierKeyInHand()", p)
        self.assertIn("local row = Juice.PROFILES[key]", p)
        self.assertIn("return Juice.profile(pickNow()) or Juice.PROFILES.wood", p)
        pick = block(j, "local function pickNow(): number", "local function profileNow()")
        self.assertIn("local exact = tierKeyOf(child)", pick)
        self.assertIn('if type(key) == "string" then', pick)
        self.assertIn("if exact then", pick)
        self.assertNotIn("SetAttribute", j)'''),
("hit sound refuses to start once tool has left the character", "sound_guard", '''        h = nblock(j, "local function hitSound")
        guard = 'if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= state.character then'
        self.assertIn(guard, h)
        self.assertLess(h.index(guard), h.index("local root = character"))
        self.assertLess(h.index(guard), h.index("ensureHitSounds(root)"))
        self.assertIn("Pickaxe feel pass 99: no hit sound starts after the pickaxe has left the character", jt)'''),
("delayed layer sound checks tool parent before playing", "layer_guard", '''        h = nblock(j, "local function hitSound")
        i = h.index("task.delay(layerDelay")
        layer = h[i:h.index("if Juice.on(\\"soundTail\\")", i)]
        self.assertIn('if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= layerCharacter then', layer)
        self.assertLess(layer.index("state.tool.Parent ~= layerCharacter"), layer.index("local layerSounds = ensureHitSounds"))
        self.assertLess(layer.index("soundEpoch ~= hitSoundEpoch"), layer.index("state.tool.Parent ~= layerCharacter"))'''),
("delayed tail sound checks tool parent before playing", "tail_guard", '''        h = nblock(j, "local function hitSound")
        i = h.index("task.delay(tailDelay")
        tail = h[i:h.index("if state.impactBreakHit == true", i)]
        self.assertIn('if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= tailCharacter then', tail)
        self.assertLess(tail.index("state.tool.Parent ~= tailCharacter"), tail.index("local tailSounds = ensureHitSounds"))
        self.assertLess(tail.index("(state.tierEpoch or 0) ~= soundTierEpoch"), tail.index("state.tool.Parent ~= tailCharacter"))'''),
("delayed break knock checks tool parent before playing", "break_guard", '''        h = nblock(j, "local function hitSound")
        i = h.index("task.delay(breakDelay")
        brk = h[i:]
        self.assertIn('if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= breakCharacter then', brk)
        self.assertLess(brk.index("state.tool.Parent ~= breakCharacter"), brk.index("local breakSounds = ensureHitSounds"))
        self.assertLess(brk.index("(state.tierEpoch or 0) ~= soundTierEpoch"), brk.index("state.tool.Parent ~= breakCharacter"))'''),
("release on unequip clears look sound epoch tier key and tool", "release_clear", '''        r = nblock(j, "local function releaseTool")
        self.assertIn("clearLook()", r)
        self.assertIn("unwrapPanelOpen()", r)
        self.assertIn("state.tierEpoch = (state.tierEpoch or 0) + 1", r)
        self.assertIn("state.impactTier = nil", r)
        self.assertIn("state.tierKey = nil", r)
        self.assertIn("state.tool = nil", r)
        cr = block(j, "keep(character.ChildRemoved:Connect(function(child)", "keep(character.AncestryChanged")
        self.assertIn("if child == state.tool or (state.tool ~= nil and state.tool.Parent ~= character) then", cr)
        self.assertIn("releaseTool()", cr)
        self.assertIn("pickaxe put away: hit juice cleared", cr)'''),
("juice load reset clears old arc timing lean and tier before watch", "juice_load", '''        load = block(j, "releaseTool()\\nclearLook()\\ndisconnectAll()\\nclearTouchMemory()", "if player.Character then\\n\\twatchCharacter")
        for line in ("releaseTool()", "clearLook()", "disconnectAll()", "clearTouchMemory()", "state.swingSlashDone = false", "state.nextSlash = 0", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "state.tierKey = nil", "state.tierEpoch = (state.tierEpoch or 0) + 1", "state.impactTier = nil"):
            self.assertIn(line, load)
        self.assertLess(j.index("releaseTool()\\nclearLook()\\ndisconnectAll()\\nclearTouchMemory()"), j.index("if player.Character then"))
        ca = block(j, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving")
        self.assertIn("releaseTool()", ca)
        self.assertIn("clearLook()", ca)
        self.assertIn("disconnectAll()", ca)
        self.assertIn("task.wait(0.6)", ca)
        self.assertIn("if player.Character ~= character then", ca)
        self.assertIn("watchCharacter(character)", block(j, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving"))
        pr = block(j, "Players.PlayerRemoving:Connect(function(leaving)", 'print(string.format("[Juice] ready:')
        self.assertIn("releaseTool()", pr)
        self.assertIn("state.character = nil", pr)
        self.assertIn("clearLook()", pr)
        self.assertIn("close(state.remoteConnections)", pr)'''),
("juice load reset stops old pooled sounds and invalidates delayed callbacks", "juice_sound_reset", '''        sh = block(j[j.rindex("stopHitSounds = function()"):], "stopHitSounds = function()", "watchSoundGui = function(target)")
        self.assertIn("soundEpoch += 1", sh)
        self.assertIn("sound:Stop()", sh)
        self.assertIn("sound:Destroy()", sh)
        cl = nblock(j, "local function clearLook()")
        self.assertIn("stopHitSounds()", cl)
        self.assertIn("Pickaxe feel pass 99", jt)
        self.assertEqual(nblock(j, "local function hitSound").count("state.tool.Parent ~= layerCharacter") + nblock(j, "local function hitSound").count("state.tool.Parent ~= tailCharacter") + nblock(j, "local function hitSound").count("state.tool.Parent ~= breakCharacter"), 3)'''),
("onImpact still drops a tool that left character and clears look", "impact_left", '''        imp = block(j, "if state.tool.Parent ~= character then", "local equippedKey = syncTierNow()")
        self.assertIn("state.tool = nil", imp)
        self.assertIn("-- Pickaxe feel pass 78: a tool that left the character clears the hit look at once, not only when ChildRemoved runs.", jt)
        self.assertIn("clearLook()", imp)
        self.assertIn("return", imp)
        self.assertIn("Pickaxe feel pass 99", jt)'''),
("guards lane only no juice SetAttribute protected files clean and hash pin", "guards", '''        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn("Right Shoulder.Transform", c)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertNotIn("FEEL_PASS_99", txt(BETA/"server/PhysicalMining.luau"))
        self.assertNotIn("FEEL_PASS_99", txt(BETA/"shared/PickaxeSwing.luau"))
        self.assertNotIn("FEEL_PASS_99", txt(BETA/"server/Save.luau"))
        self.assertNotIn("FEEL_PASS_99", txt(BETA/"shared/PickaxeJuice.luau"))
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "03be29e8fa93e8dc")'''),
]
assert len(tests) == 20, len(tests)
for i, (title, slug, body) in enumerate(tests, 1):
    (OUT / f"test_pickaxe_feel_pass99_round{i:02d}.py").write_text(HEAD.format(n=i, title=title, slug=slug, body=body), encoding="utf-8")
print("wrote", len(tests))
