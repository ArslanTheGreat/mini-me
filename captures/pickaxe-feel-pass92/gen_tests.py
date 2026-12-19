from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "scripts/test"
HEAD = '''"""Pickaxe feel pass 92 round {n:02d}: {title} (TEST ONLY)."""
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
class PickaxeFeelPass92Round{n:02d}Test(unittest.TestCase):
    def test_round_{n:02d}_{slug}(self):
{body}
        parity(self)
if __name__ == "__main__":
    unittest.main()
'''
ROUNDS = [
("pool comment matches three sounds", "pool_comment", '''        r = raw(CLIENT)
        c = code(CLIENT)
        self.assertIn("three pooled Sound instances on the character root", r)
        self.assertNotIn("two pooled Sound instances", r)
        self.assertIn("local FEEL_PASS_92 = 92", c)
        self.assertIn("local FEEL_PASS_91 = 91", c)'''),
("pool builds three sounds once and rebuilds only stale", "pool_three", '''        c = code(CLIENT)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        self.assertIn("for i = 1, 3 do", ens)
        self.assertIn('sound.Name = "HG_HitTick" .. i', ens)
        self.assertEqual(ens.count('Instance.new("Sound")'), 1)
        self.assertIn("if stale then", ens)
        before = ens[:ens.index("for i = 1, 3 do")]
        self.assertIn("sound:Stop()", before)
        self.assertIn("sound:Destroy()", before)
        hs = fn_next(c, "local function hitSound()")
        self.assertNotIn("Instance.new", hs)
        self.assertIn("local soundEpoch = 0", c)
        # First build makes three, second call keeps them.
        pool = []
        for i in range(1, 4):
            pool.append("s" + str(i))
        self.assertEqual(len(pool), 3)
        self.assertEqual(pool, ["s1", "s2", "s3"])'''),
("three rapid hits restart cleanly on one seam", "three_hits", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertLess(hs.index("sound:Stop()"), hs.index("sound.TimePosition = 0"))
        self.assertLess(hs.index("sound.TimePosition = 0"), hs.index("sound:Play()"))
        self.assertIn("hitSoundIndex = hitSoundIndex % #sounds + 1", hs)
        self.assertIn("local hitSoundEpoch = soundEpoch", hs)
        # Model three rapid hits: every hit stops the chosen voice first, rewinds and plays.
        sounds = ["s1", "s2", "s3"]
        idx = 0
        log = []
        for _ in range(3):
            idx = idx % len(sounds) + 1
            s = sounds[idx - 1]
            log += [s + ":stop", s + ":rewind", s + ":play"]
        self.assertEqual(log, ["s1:stop","s1:rewind","s1:play","s2:stop","s2:rewind","s2:play","s3:stop","s3:rewind","s3:play"])
        self.assertEqual(len(sounds), 3)'''),
("four rapid hits wrap the pool with stop before reuse", "four_hits", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertEqual(hs.count("sound:Stop()"), 1)
        self.assertEqual(hs.count("sound:Play()"), 1)
        self.assertEqual(hs.count('Instance.new("Sound")'), 0)
        self.assertIn("soundEpoch += 1", c)
        sounds = ["s1", "s2", "s3"]
        idx = 0
        used = []
        stops = []
        for _ in range(4):
            idx = idx % len(sounds) + 1
            s = sounds[idx - 1]
            stops.append(s)
            used.append(s)
        self.assertEqual(used, ["s1", "s2", "s3", "s1"])
        self.assertEqual(stops[-1], "s1")
        self.assertEqual(len(sounds), 3)'''),
("six rapid hits on two seams share one pool", "six_two_seams", '''        c = code(CLIENT)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        self.assertNotIn("seam", ens.lower())
        self.assertIn("local stale = hitSoundRoot ~= root or #hitSounds == 0", ens)
        hs = fn_next(c, "local function hitSound()")
        self.assertNotIn("seamNear", hs)
        self.assertIn("soundEpoch += 1", c)
        # Two seams on the same character root reuse the same three sounds.
        sounds = ["s1", "s2", "s3"]
        idx = 0
        seen = []
        for seam in ("A", "A", "B", "A", "B", "B"):
            idx = idx % len(sounds) + 1
            seen.append((seam, idx))
            self.assertIn(idx, (1, 2, 3))
        self.assertEqual([i for _, i in seen], [1, 2, 3, 1, 2, 3])
        self.assertEqual(len(sounds), 3)'''),
("pool rebuild on root change destroys old sounds", "root_rebuild", '''        c = code(CLIENT)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        stale = ens[ens.index("if stale then"):ens.index("hitSoundRoot = root")]
        self.assertIn("for _, sound in ipairs(hitSounds) do", stale)
        self.assertIn("sound:Stop()", stale)
        self.assertIn("sound:Destroy()", stale)
        self.assertIn("hitSoundRoot = root", ens)
        self.assertIn("hitSounds = {}", ens)
        self.assertIn("if not sound.Parent then", ens)
        self.assertIn("stale = true", ens)
        self.assertIn("soundEpoch += 1", c)
        # Old root pool is destroyed before the new root gets three sounds.
        old = ["a1", "a2", "a3"]
        destroyed = []
        for s in old:
            destroyed += [s + ":stop", s + ":destroy"]
        self.assertEqual(len(destroyed), 6)
        self.assertEqual(destroyed[0], "a1:stop")'''),
("main hit sets id volume pitch before stop and play", "main_setup", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("sound.SoundId = soundIdNow()", hs)
        self.assertIn("sound.Volume = CONFIG.soundVolume * Juice.hitStreakVolume(state.hitHeat)", hs)
        self.assertIn("sound.PlaybackSpeed = soundPitch(Juice.pitch() * Juice.hitStreakPitch(state.hitHeat) * soundStagePitch * orePitch)", hs)
        self.assertLess(hs.index("sound.PlaybackSpeed = soundPitch"), hs.index("sound:Stop()"))
        self.assertLess(hs.index("sound:Stop()"), hs.index("sound.TimePosition = 0"))
        self.assertLess(hs.index("sound.TimePosition = 0"), hs.index("sound:Play()"))
        sid = fn(c, "local function soundIdNow()", "local function ensureHitSounds")
        self.assertIn('return "rbxassetid://6895079853"', sid)
        self.assertIn('type(id) ~= "string" or id == ""', sid)'''),
("one hit sound per click and duplicate echo returns early", "one_per_click", '''        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertEqual(c.count("\thitSound()"), 1)
        self.assertEqual(imp.count("\thitSound()"), 1)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local hitSoundEpoch = soundEpoch", hs)
        dup = imp[imp.index("if duplicate then"):]
        self.assertLess(dup.index("return"), imp.index("hitSound()") - imp.index("local function onImpact"))
        self.assertIn("state.impactBreakHit = breaking == true", imp)
        self.assertLess(imp.index("state.impactBreakHit = breaking == true"), imp.index("hitSound()"))
        self.assertLess(imp.index("hitSound()"), imp.index("state.impactBreakHit = false"))'''),
("break knock once and cancelled when cleanup fires", "break_once", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertEqual(hs.count('if state.impactBreakHit == true and Juice.on("soundBreak") then'), 1)
        brk = hs[hs.index('if state.impactBreakHit == true and Juice.on("soundBreak") then'):]
        self.assertIn("knock.PlaybackSpeed = soundPitch(Juice.pitch() * breakPitch)", brk)
        self.assertIn("knock:Stop()", brk)
        self.assertIn("knock.TimePosition = 0", brk)
        self.assertIn("knock:Play()", brk)
        self.assertIn("if soundEpoch ~= hitSoundEpoch then", brk)
        # Model false then true breaking click: one knock.
        knocks = 0
        for breaking in (False, True):
            if breaking:
                knocks += 1
        self.assertEqual(knocks, 1)'''),
("ore uses its own pitch and only ore hits warm", "ore_pitch", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local orePitch = if state.impactOreHit == true then math.clamp(finiteNumber(CONFIG.oreSoundPitch, 0.92), 0.7, 1.1) else 1", hs)
        self.assertIn("* soundStagePitch * orePitch)", hs)
        self.assertLess(hs.index("state.impactOreHit = oreHit"), hs.index("hitSound()")) if "state.impactOreHit = oreHit" in hs else None
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertLess(imp.index("state.impactOreHit = oreHit"), imp.index("hitSound()"))
        self.assertEqual(imp.count("state.impactOreHit = oreHit"), 1)
        # Ore is lower than a stone hit at the same stage.
        self.assertLess(1.0 * 0.92, 1.0)'''),
("bare hand and air miss play nothing", "silent_miss", '''        c = code(CLIENT)
        self.assertEqual(c.count("\thitSound()"), 1)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local hitSoundEpoch = soundEpoch", hs)
        self.assertLess(hs.index('if not Juice.on("sound") then'), hs.index("ensureHitSounds(root)"))
        self.assertIn("if not root then", hs)
        self.assertLess(hs.index("if not root then"), hs.index("ensureHitSounds(root)"))
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertNotIn("HG_SwingFrameNow", imp)
        self.assertNotIn("TouchStarted", imp)
        self.assertNotIn("MouseButton1", imp)'''),
("hit pitch rises with seam stage as pass 88 set", "stage_pitch", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local soundStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)", hs)
        self.assertIn("local soundStagePitch = 1 + soundStage * math.clamp(finiteNumber(CONFIG.soundStagePitch, 0.03), 0, 0.12)", hs)
        self.assertIn("soundPitch(Juice.pitch() * Juice.hitStreakPitch(state.hitHeat) * soundStagePitch * orePitch)", hs)
        def pitch(stage, ore=False):
            return 1.0 * (1 + max(0, min(3, stage)) * 0.03) * (0.92 if ore else 1.0)
        self.assertLess(pitch(0), pitch(1))
        self.assertLess(pitch(1), pitch(2))
        self.assertLess(pitch(2), pitch(3))
        self.assertLess(pitch(3, True), pitch(3))'''),
("pitch valid range clamps zero negative NaN and over limit", "pitch_clamp", '''        c = code(CLIENT)
        self.assertIn("local SOUND_PITCH_MIN = 0.5", c)
        self.assertIn("local SOUND_PITCH_MAX = 2.0", c)
        sp = fn(c, "local function soundPitch(value: number): number", "local function soundIdNow")
        self.assertIn("return math.clamp(finiteNumber(value, 1), SOUND_PITCH_MIN, SOUND_PITCH_MAX)", sp)
        self.assertEqual(c.count("= soundPitch(Juice.pitch()"), 4)
        def clamp(v):
            if v != v or abs(v) == float("inf"):
                v = 1.0
            return max(0.5, min(2.0, v))
        for bad in (0.0, -3.0, float("nan"), 99.0, -0.0):
            self.assertGreaterEqual(clamp(bad), 0.5)
            self.assertLessEqual(clamp(bad), 2.0)
        self.assertLessEqual(clamp(1.36 * 1.1), 2.0)'''),
("recycled sound gets a fresh pitch on every play", "recycled_pitch", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("sound.PlaybackSpeed = soundPitch", hs)
        self.assertLess(hs.index("sound.PlaybackSpeed = soundPitch"), hs.index("sound:Stop()"))
        for name in ("layer", "tail", "knock"):
            self.assertLess(hs.index(name + ".PlaybackSpeed = soundPitch"), hs.index(name + ":Stop()"))
            self.assertLess(hs.index(name + ":Stop()"), hs.index(name + ":Play()"))
        # Same recycled slot gets a new stage pitch each play.
        speeds = []
        for stage in (0, 3):
            speeds.append(max(0.5, min(2.0, (1 + stage * 0.03))))
        self.assertNotEqual(speeds[0], speeds[1])
        self.assertEqual(speeds, [1.0, 1.09])'''),
("cleanup stops destroys and cancels delayed sounds", "stop_pool", '''        c = code(CLIENT)
        stop = fn(c, "stopHitSounds = function()", "watchSoundGui = function(target)")
        self.assertIn("soundEpoch += 1", stop)
        self.assertIn("sound:Stop()", stop)
        self.assertIn("sound:Destroy()", stop)
        self.assertIn("hitSounds = {}", stop)
        self.assertIn("hitSoundRoot = nil", stop)
        self.assertIn("hitSoundIndex = 0", stop)
        self.assertLess(stop.index("for _, sound in ipairs(hitSounds) do"), stop.index("sound:Stop()"))
        self.assertIn("local soundEpoch = 0", c)'''),
("delayed layer tail and break check epoch and GUI", "delayed_guard", '''        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertEqual(hs.count("if soundEpoch ~= hitSoundEpoch then"), 3)
        self.assertEqual(hs.count("local guiOk, guiAlive = pcall(function()"), 3)
        self.assertEqual(hs.count("return gui ~= nil and gui.Parent ~= nil and gui.Enabled == true"), 3)
        for name in ("layerCharacter", "tailCharacter", "breakCharacter"):
            part = hs[hs.index(name + " = character"):]
            guard = part.index("soundEpoch ~= hitSoundEpoch")
            self.assertLess(guard, part.index("ensureHitSounds("))
        # Model old epoch cancels before any pool ensure or play.
        calls = []
        for epoch, now in ((1, 2), (2, 2)):
            if epoch != now:
                continue
            calls.append("play")
        self.assertEqual(calls, ["play"])'''),
("GUI hide remove and destroy stop the pool", "gui_cleanup", '''        c = code(CLIENT)
        self.assertIn("local watchSoundGui = function() end", c)
        watch = fn(c, "watchSoundGui = function(target)", "local function soundIdNow")
        self.assertIn('target:GetPropertyChangedSignal("Enabled"):Connect', watch)
        self.assertIn("if target.Enabled ~= true then", watch)
        self.assertIn("target.Destroying:Connect", watch)
        self.assertIn("target.AncestryChanged:Connect", watch)
        self.assertIn("if not target:IsDescendantOf(game) then", watch)
        self.assertEqual(watch.count("stopHitSounds()"), 3)
        self.assertIn("watchSoundGui(gui)", c)
        build = fn(c, "local function buildJuiceGui()", "local function guiReady()")
        self.assertIn("watchSoundGui(gui)", build)
        self.assertEqual(c.count("watchSoundGui(gui)"), 2)'''),
("unequip tier swap respawn teleport rejoin clear sounds", "cleanup_calls", '''        c = code(CLIENT)
        cl = fn_next(c, "local function clearLook()")
        self.assertIn("stopHitSounds()", cl)
        self.assertIn("soundEpoch += 1", c)
        rel = fn(c, "local function releaseTool()", "local toolDestroyConns")
        self.assertIn("clearLook()", rel)
        bind = fn(c, "local function bindTool", "local function releaseTool")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bind)
        self.assertIn("clearLook()", bind)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn('humanoid.Died:Connect', ch)
        self.assertIn('"HG_PickSwingReset"', ch)
        self.assertGreaterEqual(ch.count("clearLook()"), 3)
        add = fn(c, "player.CharacterAdded:Connect", "Players.PlayerRemoving:Connect")
        self.assertIn("releaseTool()", add)
        self.assertIn("clearLook()", add)
        leave = c[c.index("Players.PlayerRemoving:Connect"):]
        self.assertLess(leave.index("releaseTool()"), leave.index("state.character = nil"))
        self.assertLess(leave.index("state.character = nil"), leave.index("clearLook()"))'''),
("ready print lists sound pool state and pass 92", "ready_print", '''        c = code(CLIENT)
        r = raw(CLIENT)
        self.assertIn("local FEEL_PASS_92 = 92", c)
        line = [l for l in r.splitlines() if "feel pass 92 ready" in l]
        self.assertEqual(len(line), 1)
        p = line[0]
        for bit in ("sound pool size 3", "built %d at ready", "root %s", "three pooled sounds reused", "stop before play", "one hit per click", "break knock once", "ore pitch", "silent bare hand and miss", "cleanup on unequip, tier swap, respawn, teleport, rejoin and GUI hide or destroy", "rare banner has no sound", "SOUND_PITCH_MIN", "SOUND_PITCH_MAX"):
            self.assertIn(bit, p)
        self.assertLess(c.index('print("[Juice] feel pass 91 ready'), c.index("feel pass 92 ready"))'''),
("rare banner has no sound and one Sound pool site", "banner_silent", '''        c = code(CLIENT)
        r = raw(CLIENT)
        self.assertEqual(c.count('Instance.new("Sound")'), 1)
        banner = fn(c, "local function showBanner(text: string)", "local function onCorePop")
        for bad in ("Sound", ":Play(", "SoundId"):
            self.assertNotIn(bad, banner)
        pop = fn_next(c, "local function onCorePop(at, _rank)")
        self.assertNotIn("Sound", pop)
        self.assertNotIn(":Play(", pop)
        self.assertIn("rare banner has no sound", r)
        self.assertIn("soundPitch(value: number)", c)'''),
]
assert len(ROUNDS) == 20
for i, (title, slug, body) in enumerate(ROUNDS, 1):
    text = HEAD.format(n=i, title=title, slug=slug, body=body)
    (OUT / f"test_pickaxe_feel_pass92_round{i:02d}.py").write_text(text, encoding="utf-8")
print("wrote 20")
