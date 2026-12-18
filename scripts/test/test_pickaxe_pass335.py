"""Pass 335 pickaxe chop audit (TEST ONLY): 20 rounds on pass 334 work and the Forge hit.

Repo-side audit only. No Studio Play ran in this chat, no save and no lock were touched, so
every round is TEST ONLY and docs/R6-ACCEPTANCE.md rows 7 and 10 stay OPEN.

Two real faults were found and fixed with the smallest source change:
- round 10: PickaxeSwing compared the accumulated clock with `>= 7/30` and `>= 20/30` with no
  tolerance, so at 30/60/90/120 fps floating-point accumulation missed the exact frame:
  contact fired one tick late (frame 8 at 30 fps) and the clip ended one tick late. The same
  1e-6 tolerance as PickaxeClip.patternStep now keeps contact on frame 7 and the end on 20.
- round 06: PickaxeHit.powerOf returned NaN for a NaN value instead of the old strike clamp of
  1 (`math.max(1, math.floor(...))` maps NaN to 1 in Luau); `not (n >= 1)` restores that.

Real Luau execution runs the actual PickaxeClip, PickaxeHit, PickaxeSwing and PhysicalMining
modules through small headless shims when a `luau` binary is present.
"""

from __future__ import annotations

import importlib.util
import json
import math
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SHARED = SRC / "shared"
SERVER = SRC / "server"
CLIENT = SRC / "client"
HIT = SHARED / "PickaxeHit.luau"
CLIP = SHARED / "PickaxeClip.luau"
SWING = SHARED / "PickaxeSwing.luau"
PICKAXE = SHARED / "Pickaxe.luau"
LADDER = SHARED / "PickaxeLadder.luau"
MINING = SERVER / "PhysicalMining.luau"
MINECLIENT = CLIENT / "MineLifeClient.luau"
REPORT = ROOT / "docs" / "PICKAXE-AUDIT-PASS335.md"
STUDY = ROOT / "docs" / "PICKAXE-CONTACT-STUDY.md"
BLOCKER = ROOT / "docs" / "PICKAXE-SWING-BLOCKER.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
README = ROOT / "README.md"
BOARD = ROOT / "BOARD-BUFFY.md"
PROOF = ROOT / "captures" / "pickaxe-clip-8860" / "proof.json"
SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def _run_luau(source: str) -> str:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "spec.luau"
        path.write_text(source, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder,
                             capture_output=True, text=True, timeout=60)
    if run.returncode != 0:
        raise AssertionError(run.stdout + run.stderr)
    return run.stdout


def _clip_body() -> str:
    return re.sub(r"\nreturn PickaxeClip\s*$", "", text(CLIP).rstrip())


def _hit_body() -> str:
    return text(HIT).replace(
        'local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))', "")


def _module_prefix() -> str:
    header = (
        "local Enum = { AnimationPriority = { Action2 = 0 } }\n"
        "if not math.clamp then\n"
        "\tmath.clamp = function(x, lo, hi) return math.max(lo, math.min(hi, x)) end\n"
        "end\n"
    )
    return (
        header
        + "local PickaxeClip = (function()\n" + _clip_body() + "\n\treturn PickaxeClip\nend)()\n"
        + "local PickaxeHit = (function()\n" + _hit_body() + "\nend)()\n"
    )


def _run_module(body: str) -> str:
    return _run_luau(_module_prefix() + body)


def _bare_module():
    path = Path(__file__).with_name("test_bare_hands.py")
    spec = importlib.util.spec_from_file_location("_pass335_bare_hands", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_BARE = _bare_module()
_MINING_COMMON = r'''
local aim = Vector3.new(0, 0, -1)
local bad = 0
local function want(ok, what)
    if not ok then bad += 1; print("BAD " .. what) end
end
local function placeSeam(seam, dist)
    for _, part in ipairs(seam:GetDescendants()) do
        if part:IsA("BasePart") then
            part.Position = Vector3.new(0, 0, 6 - dist)
            part.CFrame = CFrame.new(0, 0, 6 - dist)
        end
    end
end
local function setTier(player, tier)
    for _, child in ipairs(player.Character:GetChildren()) do
        if child.ClassName == "Tool" then child:SetAttribute("Tier", tier) end
    end
end
'''


def _run_mining(body: str) -> str:
    prefix = _BARE.SPEC.split('local Mining = require("./Harness")')[0]
    script = (prefix + 'local Mining = require("./Harness")\n' + _MINING_COMMON + body
              + '\nassert(bad == 0, "pass 335 mining checks failed, BAD=" .. tostring(bad))\n')
    return _BARE._run_luau_spec(script)


def _swing_shim() -> str:
    return r'''
local rawTypeof = typeof
typeof = function(v)
    if type(v) == "table" and rawget(v, "ClassName") ~= nil then
        return "Instance"
    end
    return rawTypeof(v)
end
local function signal()
    local s = { handlers = {} }
    function s:Connect(fn)
        table.insert(self.handlers, fn)
        return { Disconnect = function() end }
    end
    function s:Fire(...)
        for _, fn in ipairs(self.handlers) do fn(...) end
    end
    return s
end

local V3 = {}
V3.__index = function(v, k)
    if k == "Magnitude" then return math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z) end
    if k == "Unit" then
        local m = math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z)
        if m < 1e-9 then return Vector3.new(0, 0, 0) end
        return Vector3.new(v.X / m, v.Y / m, v.Z / m)
    end
    return V3[k]
end
V3.__add = function(a, b) return Vector3.new(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
V3.__sub = function(a, b) return Vector3.new(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
V3.__mul = function(a, b)
    if type(a) == "number" then return Vector3.new(a * b.X, a * b.Y, a * b.Z) end
    if type(b) == "number" then return Vector3.new(a.X * b, a.Y * b, a.Z * b) end
    return Vector3.new(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
end
V3.__unm = function(a) return Vector3.new(-a.X, -a.Y, -a.Z) end
V3.Dot = function(a, b) return a.X * b.X + a.Y * b.Y + a.Z * b.Z end
Vector3 = {}
function Vector3.new(x, y, z)
    return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0, __type = "Vector3" }, V3)
end
Vector3.zero = Vector3.new(0, 0, 0)

local CF = {}
function CF.new(x, y, z)
    local pos
    if type(x) == "table" and x.X then pos = Vector3.new(x.X, x.Y, x.Z)
    else pos = Vector3.new(x or 0, y or 0, z or 0) end
    return setmetatable({ Position = pos, __type = "CFrame" }, CF)
end
function CF.Angles() return CF.new(0, 0, 0) end
CF.__mul = function(a, b)
    if b == nil then return a end
    if type(b) == "table" and b.__type == "Vector3" then
        return Vector3.new(a.Position.X + b.X, a.Position.Y + b.Y, a.Position.Z + b.Z)
    end
    if type(b) == "table" and b.__type == "CFrame" then
        return CF.new(a.Position.X + b.Position.X, a.Position.Y + b.Position.Y,
            a.Position.Z + b.Position.Z)
    end
    return a
end
CFrame = setmetatable({ identity = CF.new(0, 0, 0) }, { __index = CF })
function CFrame.new(...) return CF.new(...) end
function CFrame.Angles(...) return CF.Angles(...) end
function CFrame.lookAt(a) return CF.new(a) end

if not math.clamp then
    math.clamp = function(x, lo, hi) return math.max(lo, math.min(hi, x)) end
end
Enum = {
    RenderPriority = { Character = { Value = 100 } },
    AnimationPriority = { Action2 = 0 },
}
task = {
    spawn = function(fn) if fn then fn() end end,
    delay = function(_, fn) if fn then fn() end end,
    wait = function() end,
}

local function node(className, name)
    local n = { ClassName = className, Name = name or "", _children = {}, _attributes = {} }
    function n:IsA(c)
        if self.ClassName == c then return true end
        if c == "BasePart" and (self.ClassName == "Part" or self.ClassName == "MeshPart") then return true end
        if c == "Instance" then return true end
        return false
    end
    function n:FindFirstChild(name)
        for _, c in ipairs(self._children) do if c.Name == name then return c end end
        return nil
    end
    function n:FindFirstChildOfClass(c)
        for _, child in ipairs(self._children) do if child.ClassName == c then return child end end
        return nil
    end
    function n:GetChildren()
        local out = {}
        for i, c in ipairs(self._children) do out[i] = c end
        return out
    end
    function n:GetDescendants()
        local out = {}
        local function walk(p)
            for _, c in ipairs(p._children) do table.insert(out, c); walk(c) end
        end
        walk(self)
        return out
    end
    function n:SetAttribute(k, v) self._attributes[k] = v end
    function n:GetAttribute(k) return self._attributes[k] end
    function n:Add(child) child.Parent = self; table.insert(self._children, child); return child end
    return n
end

local Players = node("Players", "Players")
Players._players = {}
function Players:GetPlayers() return self._players end
function Players:GetPlayerFromCharacter(ch)
    for _, p in ipairs(self._players) do if p.Character == ch then return p end end
    return nil
end
Players.PlayerAdded = signal()
Players.PlayerRemoving = signal()

local PRE_SIM = nil
local RENDER_CB = nil
local RunService = node("RunService", "RunService")
RunService.PreSimulation = signal()
RunService.RenderStepped = { Wait = function() end }
function RunService:BindToRenderStep(name, priority, fn) RENDER_CB = fn end

local ReplicatedStorage = node("ReplicatedStorage", "ReplicatedStorage")
local Workspace = node("Workspace", "Workspace")
local CLOCK = 0
function Workspace:GetServerTimeNow() CLOCK += 0.001; return CLOCK end
local services = { Players = Players, ReplicatedStorage = ReplicatedStorage, RunService = RunService }
game = { GetService = function(_, name) return services[name] end }
workspace = Workspace
'''


def _swing_prefix() -> str:
    swing = re.sub(r"\nreturn PickaxeSwing\s*$", "", text(SWING).rstrip())
    swing = swing.replace(
        'local PickaxeClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeClip"))',
        "")
    return (
        _swing_shim()
        + "local PickaxeClip = (function()\n" + _clip_body() + "\n\treturn PickaxeClip\nend)()\n"
        + "local PickaxeSwing = (function()\n" + swing + "\n\treturn PickaxeSwing\nend)()\n"
        + "PRE_SIM = RunService.PreSimulation.handlers[1]\n"
    )


_SWING_HELPERS = r'''
local TICK = 0
local function makeCharacter()
    local character = node("Model", "Character")
    character.Parent = workspace
    character.AncestryChanged = signal()
    local arm = node("Part", "Right Arm")
    arm.CFrame = CFrame.new(1, 0.5, 0)
    arm.Position = Vector3.new(1, 0.5, 0)
    character:Add(arm)
    local torso = node("Part", "Torso")
    character:Add(torso)
    local rootPart = node("Part", "HumanoidRootPart")
    character:Add(rootPart)
    local shoulder = node("Motor6D", "Right Shoulder")
    shoulder.C0 = CFrame.new(1, 0.5, 0)
    torso:Add(shoulder)
    local rootJoint = node("Motor6D", "RootJoint")
    rootJoint.C0 = CFrame.new(0, 2.9, 0)
    rootPart:Add(rootJoint)
    local hum = node("Humanoid", "Humanoid")
    hum.Health = 100
    hum.Sit = false
    hum.PlatformStand = false
    hum.WalkSpeed = 16
    hum.JumpPower = 50
    hum.CameraOffset = Vector3.zero
    hum.Died = signal()
    character:Add(hum)
    local tool = node("Tool", "Wood Pickaxe")
    tool:SetAttribute("ToolId", "pickaxe")
    local handle = node("Part", "Handle")
    handle.Size = Vector3.new(3.3, 0.18, 0.18)
    handle.CFrame = CFrame.new(1, 0.6, 0)
    handle.Position = Vector3.new(1, 0.6, 0)
    tool:Add(handle)
    character:Add(tool)
    return character, shoulder, rootJoint, tool
end

local function drive(fps, hold)
    local character = makeCharacter()
    local player = node("Player", "Tester")
    player.Character = character
    player:SetAttribute("HG_SwingHold", hold)
    table.insert(Players._players, player)
    local impacts = {}
    TICK = 0
    PickaxeSwing.play(character, "swing", function()
        table.insert(impacts, {
            tick = TICK,
            at = character:GetAttribute("HG_ImpactAt"),
            frame = character:GetAttribute("HG_SwingFrameNow"),
        })
    end)
    local endTick = nil
    for tick = 1, 400 do
        TICK = tick
        PRE_SIM(1 / fps)
        if character:GetAttribute("HG_SwingDone") == true then
            endTick = tick
            break
        end
    end
    table.remove(Players._players)
    return character, impacts, endTick
end
'''


def _run_swing(body: str) -> str:
    return _run_luau(_swing_prefix() + _SWING_HELPERS + body)


class PickaxePass335Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.hit_raw = text(HIT)
        cls.hit = code_only(cls.hit_raw)
        cls.clip_raw = text(CLIP)
        cls.clip = code_only(cls.clip_raw)
        cls.swing_raw = text(SWING)
        cls.swing = code_only(cls.swing_raw)
        cls.pickaxe_raw = text(PICKAXE)
        cls.pickaxe = code_only(cls.pickaxe_raw)
        cls.mining_raw = text(MINING)
        cls.mining = code_only(cls.mining_raw)
        cls.client_raw = text(MINECLIENT)
        cls.client = code_only(cls.client_raw)

    # Round 01
    def test_round01_tree_baseline_and_report_shape(self) -> None:
        self.assertTrue(REPORT.exists(), "docs/PICKAXE-AUDIT-PASS335.md must exist")
        report = text(REPORT)
        for number in range(1, 21):
            self.assertIn("### Round %02d" % number, report, "round %02d heading missing" % number)
        self.assertEqual(20, report.count("### Round "))
        for section in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**"):
            self.assertEqual(20, report.count(section), "each round needs one " + section)
        self.assertIn("TEST ONLY", report)
        self.assertIn("No Studio Play", report)
        # Earlier passes stay intact.
        self.assertIn("## Pass 331:", text(BLOCKER))
        self.assertIn("## Pass 334:", text(BLOCKER))
        self.assertIn("## Pass 336:", text(STUDY))
        self.assertTrue((ROOT / "scripts" / "test" / "test_pickaxe_pass333_audit.py").exists())
        self.assertTrue((ROOT / "scripts" / "test" / "test_pickaxe_forge_hit.py").exists())

    # Round 02
    def test_round02_forge_hit_landing_scope_and_wiring(self) -> None:
        self.assertIn('WaitForChild("Shared"):WaitForChild("PickaxeHit")', self.mining)
        self.assertIn("local REACH = PickaxeHit.REACH", self.mining)
        self.assertNotIn("local REACH = 13", self.mining)
        self.assertIn("PickaxeHit.REACH = 13", self.hit)
        self.assertIn("PickaxeHit.FACING_MIN = 0.1", self.hit)
        self.assertIn("local PickaxeClip = require(script.Parent:WaitForChild(\"PickaxeClip\"))", self.hit_raw)
        project = json.loads(text(ROOT / "projects" / "hidden-gems-beta" / "default.project.json"))
        self.assertEqual({"$path": "src/shared"},
                         project["tree"]["ReplicatedStorage"]["Shared"],
                         "PickaxeHit must land in ReplicatedStorage.Shared")
        self.assertTrue(HIT.exists())

    # Round 03
    def test_round03_timing_constants_come_from_the_locked_clip(self) -> None:
        out = _run_module(r'''
local function near(a, b) return math.abs(a - b) < 1e-9 end
assert(PickaxeHit.FPS == 30 and PickaxeHit.FPS == PickaxeClip.FPS, "30 fps")
assert(PickaxeHit.FRAMES == 20 and PickaxeHit.FRAMES == PickaxeClip.LENGTH_FRAMES, "20 frames")
assert(PickaxeHit.CONTACT_FRAME == 7 and PickaxeHit.CONTACT_FRAME == PickaxeClip.CONTACT_FRAME, "contact frame 7")
assert(near(PickaxeHit.CONTACT_TIME, 7 / 30) and PickaxeHit.CONTACT_TIME == PickaxeClip.CONTACT_TIME, "contact time 7/30")
assert(PickaxeClip.PATTERN_CONTACT_FRAMES[1] == 7 and PickaxeClip.PATTERN_CONTACT_FRAMES[2] == 7
    and PickaxeClip.PATTERN_CONTACT_FRAMES[3] == 7, "all three pattern contact frames 7")
print("R03_OK")
''')
        self.assertIn("R03_OK", out)

    # Round 04
    def test_round04_range_boundary_and_explicit_reach(self) -> None:
        out = _run_module(r'''
assert(PickaxeHit.REACH == 13, "reach is 13")
assert(PickaxeHit.inRange(13, 1.0) == true, "13 studs lands")
assert(PickaxeHit.inRange(13.0001, 1.0) == false, "13.0001 refused")
assert(PickaxeHit.inRange(13.01, 1.0) == false, "13.01 refused")
assert(PickaxeHit.inRange(0, 1.0) == true, "zero distance in range")
assert(PickaxeHit.inRange(10, 1.0, 9.99) == false, "explicit reach 9.99 refuses 10")
assert(PickaxeHit.inRange(10, 1.0, 10) == true, "explicit reach 10 accepts 10")
assert(PickaxeHit.inRange(10, 1.0, nil) == true, "nil reach falls back to 13")
assert(PickaxeHit.inRange(20, 1.0, 20) == true, "explicit reach 20 accepts 20")
assert(PickaxeHit.inRange(20.01, 1.0, 20) == false, "explicit reach 20 refuses 20.01")
assert(PickaxeHit.inRange(20, 1.0, "25") == true, "numeric string reach 25")
assert(PickaxeHit.inRange("garbage", 1.0) == false, "bad distance refuses")
assert(PickaxeHit.inRange(5, nil) == false, "missing facing refuses")
print("R04_OK")
''')
        self.assertIn("R04_OK", out)

    # Round 05
    def test_round05_facing_arc_and_refusal_reason_order(self) -> None:
        out = _run_module(r'''
assert(PickaxeHit.FACING_MIN == 0.1, "facing floor 0.1")
assert(PickaxeHit.inRange(5, 0.1) == false, "facing 0.1 is the refused edge")
assert(PickaxeHit.inRange(5, 0.1000001) == true, "just above 0.1 is inside")
assert(PickaxeHit.inRange(5, 0.11) == true, "0.11 inside")
assert(PickaxeHit.inRange(5, 0.0) == false, "sideways refused")
assert(PickaxeHit.inRange(5, -1.0) == false, "behind refused")
assert(PickaxeHit.inRange(5, 1.0) == true, "straight ahead accepted")
local ok, why = PickaxeHit.canHit(1, 5, 5, 0.0)
assert(ok == false and why == "range", "range is checked before power, got " .. tostring(why))
local ok2, why2 = PickaxeHit.canHit(1, 5, 5, 0.9)
assert(ok2 == false and why2 == "power", "power reason, got " .. tostring(why2))
local ok3, why3 = PickaxeHit.canHit(5, 1, 13, 0.11)
assert(ok3 == true and why3 == "hit", "edge hit, got " .. tostring(why3))
print("R05_OK")
''')
        self.assertIn("R05_OK", out)

    # Round 06
    def test_round06_level_gate_and_nan_clamp_fix(self) -> None:
        out = _run_module(r'''
assert(PickaxeHit.powerMeets(2, 2) == true, "tier 2 meets requirement 2")
assert(PickaxeHit.powerMeets(1, 2) == false, "tier 1 is short of requirement 2")
assert(PickaxeHit.powerMeets(8, 1) == true and PickaxeHit.powerMeets(3, 3) == true, "ladder levels")
assert(PickaxeHit.powerOf(0) == 1 and PickaxeHit.powerOf(-4) == 1 and PickaxeHit.powerOf(nil) == 1, "floor at 1")
assert(PickaxeHit.powerOf(2.9) == 2 and PickaxeHit.powerOf("4.8") == 4, "floor whole level")
local nan = 0 / 0
assert(PickaxeHit.powerOf(nan) == 1, "NaN clamps to 1, got " .. tostring(PickaxeHit.powerOf(nan)))
assert(PickaxeHit.powerMeets(nan, 1) == true and PickaxeHit.powerMeets(nan, 2) == false, "NaN pick is tier 1")
local ok, why = PickaxeHit.canHit(nan, 2, 6, 0.9)
assert(ok == false and why == "power", "NaN pick still refuses a tier 2 seam")
print("R06_OK")
''')
        self.assertIn("R06_OK", out)
        self.assertIn("if not n or not (n >= 1) then", self.hit)

    # Round 07
    def test_round07_server_strike_one_hit_per_gap_and_refusal_untouched(self) -> None:
        out = _run_mining(r'''
local seam = makeSeam("Seam_hit", 4, 1)
HG.FOLDERS = { makeFolder(seam) }
local p = makePlayer("HitTester", 1, true)
setTier(p, "wood")
HG.CLOCK = 50
want(Mining.strike(p, aim) == true, "wood pick lands on a tier 1 seam")
want(seam:GetAttribute("MineStr") == 1, "one hit lands, MineStr 1, got " .. tostring(seam:GetAttribute("MineStr")))
HG.CLOCK = 50.2
local cool = Mining.strike(p, aim)
want(cool == false, "second click inside the gap is refused")
want(seam:GetAttribute("MineStr") == 1, "cooldown leaves MineStr at 1")
want(p:GetAttribute("HG_LastRefusal") == "the pick is still on cooldown, 0.70 s of 0.90 s left",
    "cooldown text: " .. tostring(p:GetAttribute("HG_LastRefusal")))
HG.CLOCK = 51
want(Mining.strike(p, aim) == true, "after the gap a new click lands")
want(seam:GetAttribute("MineStr") == 2, "second click lands one more hit, MineStr 2")
print("R07_OK mineStr=" .. tostring(seam:GetAttribute("MineStr")))
''')
        self.assertIn("R07_OK mineStr=2", out)

    # Round 08
    def test_round08_true_reach_uses_the_seam_box_not_the_pivot(self) -> None:
        out = _run_mining(r'''
local nearSeam = makeSeam("Seam_at13", 4, 1)
placeSeam(nearSeam, 13)
nearSeam.Position = Vector3.new(0, 300, 300)
HG.FOLDERS = { makeFolder(nearSeam) }
local p1 = makePlayer("FarPivot", 1, true)
setTier(p1, "wood")
HG.CLOCK = 10
local hit = Mining.strike(p1, aim)
want(hit == true, "seam face at exactly 13 studs lands even with the pivot far away")
want(nearSeam:GetAttribute("MineStr") == 1, "13-stud seam takes the hit")
local outSeam = makeSeam("Seam_at1301", 4, 1)
placeSeam(outSeam, 13.01)
outSeam.Position = Vector3.new(0, 300, 300)
HG.FOLDERS = { makeFolder(outSeam) }
local p2 = makePlayer("Out1301", 1, true)
setTier(p2, "wood")
HG.CLOCK = 20
local far = Mining.strike(p2, aim)
want(far == false, "13.01 studs is refused")
want(outSeam:GetAttribute("MineStr") == nil, "out of range seam is untouched")
want(p2:GetAttribute("HG_LastRefusal") == "nearest seam Seam_at1301 is 13.01 studs away, reach is 13 (aim 0.00,0.00,-1.00)",
    "reach refusal text: " .. tostring(p2:GetAttribute("HG_LastRefusal")))
print("R08_OK hit=" .. tostring(hit) .. " far=" .. tostring(far))
''')
        self.assertIn("R08_OK hit=true far=false", out)

    # Round 09
    def test_round09_seam_pick_attribute_and_equipped_tool_tier(self) -> None:
        out = _run_mining(r'''
local s3 = makeSeam("Seam_pick3", 4, 3)
HG.FOLDERS = { makeFolder(s3) }
local pStone = makePlayer("Stone", 1, true)
setTier(pStone, "stone")
HG.CLOCK = 100
local r1 = Mining.strike(pStone, aim)
want(r1 == false, "tier 2 stone pick refused on a Pick 3 seam")
want(pStone:GetAttribute("HG_LastRefusal") == "This seam needs a Copper Pickaxe.",
    "Pick 3 refusal: " .. tostring(pStone:GetAttribute("HG_LastRefusal")))
want(s3:GetAttribute("MineStr") == nil, "refused seam untouched")
s3:SetAttribute("Pick", 1)
local r1b = Mining.strike(pStone, aim)
want(r1b == true, "a refusal does not spend the swing or set the cooldown; same clock now lands")
want(s3:GetAttribute("MineStr") == 1, "lands after the requirement drops to 1")
local s3b = makeSeam("Seam_pick3b", 4, 3)
HG.FOLDERS = { makeFolder(s3b) }
local pCopper = makePlayer("Copper", 1, true)
setTier(pCopper, "copper")
HG.CLOCK = 110
want(Mining.strike(pCopper, aim) == true, "copper Tier (3) beats BETA_Pick 1 on Pick 3")
local s2 = makeSeam("Seam_pick2", 4, 2)
HG.FOLDERS = { makeFolder(s2) }
local pWoodHigh = makePlayer("WoodHigh", 5, true)
setTier(pWoodHigh, "wood")
HG.CLOCK = 120
local r2 = Mining.strike(pWoodHigh, aim)
want(r2 == false, "equipped wood Tier beats BETA_Pick 5")
want(pWoodHigh:GetAttribute("HG_LastRefusal") == "This seam needs a Stone Pickaxe.",
    "Pick 2 refusal: " .. tostring(pWoodHigh:GetAttribute("HG_LastRefusal")))
local sNone = makeSeam("Seam_nopick", 4, 1)
sNone:SetAttribute("Pick", nil)
HG.FOLDERS = { makeFolder(sNone) }
local pTier1 = makePlayer("Tier1", 1, true)
setTier(pTier1, "wood")
HG.CLOCK = 130
want(Mining.strike(pTier1, aim) == true, "missing Pick attribute defaults to 1")
local sZero = makeSeam("Seam_zero", 4, 0)
HG.FOLDERS = { makeFolder(sZero) }
local pTier1b = makePlayer("Tier1b", 1, true)
setTier(pTier1b, "wood")
HG.CLOCK = 140
want(Mining.strike(pTier1b, aim) == true, "Pick 0 clamps to 1")
local sStr = makeSeam("Seam_str", 4, 2)
sStr:SetAttribute("Pick", "2")
HG.FOLDERS = { makeFolder(sStr) }
local pTier2 = makePlayer("Tier2", 1, true)
setTier(pTier2, "stone")
HG.CLOCK = 150
want(Mining.strike(pTier2, aim) == true, "Pick string '2' reads as requirement 2")
print("R09_OK")
''')
        self.assertIn("R09_OK", out)

    # Round 10
    def test_round10_swing_clock_fires_contact_at_frame7_and_ends_at_frame20(self) -> None:
        out = _run_swing(r'''
local cases = {
    { 30, 7, 20 },
    { 60, 14, 40 },
    { 90, 21, 60 },
    { 120, 28, 80 },
    { 144, 34, 96 },
}
for _, case in ipairs(cases) do
    local fps, wantContact, wantEnd = case[1], case[2], case[3]
    local character, impacts, endTick = drive(fps, nil)
    assert(#impacts == 1, "fps " .. fps .. " one impact, got " .. #impacts)
    assert(impacts[1].tick == wantContact, "fps " .. fps .. " contact tick " .. impacts[1].tick
        .. " want " .. wantContact)
    assert(endTick == wantEnd, "fps " .. fps .. " end tick " .. tostring(endTick) .. " want " .. wantEnd)
    assert(character:GetAttribute("HG_ImpactFrame") == 7, "contact frame attribute 7")
    assert(character:GetAttribute("HG_SwingDone") == true, "swing done at the end")
    assert(impacts[1].frame >= 7 - 1e-6 and impacts[1].frame < 7 + 30 / fps,
        "fps " .. fps .. " contact pose is the first frame at/after 7, got " .. tostring(impacts[1].frame))
    assert(impacts[1].at >= 7 / 30 - 1e-6 and impacts[1].at < 7 / 30 + 1 / fps,
        "contact elapsed near 7/30, got " .. tostring(impacts[1].at))
end

-- The old comparison without the tolerance fired one tick late at 30 fps.
local elapsed = 0
for _ = 1, 7 do elapsed += 1 / 30 end
assert(not (elapsed >= 7 / 30), "floating sum at tick 7 is one step below 7/30")
assert(elapsed >= 7 / 30 - 1e-6, "1e-6 tolerance accepts tick 7")
assert(PickaxeSwing.CLOCK_EPS == 1e-6, "swing tolerance 1e-6")

-- Holding on the contact frame still fires one impact.
local held, heldImpacts = drive(30, true)
assert(#heldImpacts == 1, "held contact fires once, got " .. #heldImpacts)
assert(math.abs(heldImpacts[1].frame - 7) < 1e-6, "held pose frame ~7")
print("R10_OK ticks=7/14/21/28/34 ends=20/40/60/80/96")
''')
        self.assertIn("R10_OK ticks=7/14/21/28/34 ends=20/40/60/80/96", out)

    # Round 11
    def test_round11_refusal_texts_are_unchanged(self) -> None:
        self.assertIn('local shown = string.format("%.2f", nearestD)', self.mining)
        self.assertIn('string.format("nearest seam %s is %s studs away, reach is %d", tostring(nearestName), shown, REACH)', self.mining)
        self.assertIn('string.format("nearest seam %s is behind the swing, %.1f studs away", tostring(nearestName), nearestD)', self.mining)
        self.assertIn('string.format("This seam needs a %s.", Config.picks[need] or "better pick")', self.mining)
        out = _run_mining(r'''
local sBack = makeSeam("Seam_back", 4, 1)
for _, part in ipairs(sBack:GetDescendants()) do
    if part:IsA("BasePart") then
        part.Position = Vector3.new(0, 0, 14)
        part.CFrame = CFrame.new(0, 0, 14)
    end
end
HG.FOLDERS = { makeFolder(sBack) }
local pBack = makePlayer("Back", 1, true)
setTier(pBack, "wood")
HG.CLOCK = 200
want(Mining.strike(pBack, aim) == false, "behind arc refused")
want(pBack:GetAttribute("HG_LastRefusal") == "nearest seam Seam_back is behind the swing, 4.0 studs away (aim 0.00,0.00,-1.00)",
    "behind text: " .. tostring(pBack:GetAttribute("HG_LastRefusal")))
local sFar = makeSeam("Seam_far", 4, 1)
placeSeam(sFar, 13.01)
HG.FOLDERS = { makeFolder(sFar) }
local pFar = makePlayer("Far", 1, true)
setTier(pFar, "wood")
HG.CLOCK = 210
want(Mining.strike(pFar, aim) == false, "out of range refused")
want(pFar:GetAttribute("HG_LastRefusal") == "nearest seam Seam_far is 13.01 studs away, reach is 13 (aim 0.00,0.00,-1.00)",
    "range text: " .. tostring(pFar:GetAttribute("HG_LastRefusal")))
local sNeed = makeSeam("Seam_need", 4, 2)
HG.FOLDERS = { makeFolder(sNeed) }
local pNeed = makePlayer("Need", 1, true)
setTier(pNeed, "wood")
HG.CLOCK = 220
want(Mining.strike(pNeed, aim) == false, "tier refusal")
want(pNeed:GetAttribute("HG_LastRefusal") == "This seam needs a Stone Pickaxe.",
    "tier text: " .. tostring(pNeed:GetAttribute("HG_LastRefusal")))
want(pNeed:GetAttribute("BETA_Toast") == "This seam needs a Stone Pickaxe.", "toast text unchanged")
print("R11_OK")
''')
        self.assertIn("R11_OK", out)

    # Round 12
    def test_round12_locked_pose_and_grip_values_are_untouched(self) -> None:
        for row in (
            "strikeKey(4, 60, 0, -45, 0)",
            "strikeKey(7, -30, -40, -45, 30)",
            "strikeKey(12, -30, 0, -65, 30)",
            "strikeKey(7, -30, 55, -45, 30)",
            "strikeKey(7, -30, -55, -45, 30)",
        ):
            self.assertIn(row, self.clip)
        for line in (
            "PickaxeClip.ROOT_CAP_DEG = 8",
            "PickaxeClip.PITCH_CAP_DEG = 95",
            "PickaxeClip.FPS = 30",
            "PickaxeClip.LENGTH_FRAMES = 20",
            "PickaxeClip.CONTACT_FRAME = 7",
            "PickaxeClip.CONTACT_TIME = 7 / 30",
            "PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }",
            "PickaxeClip.PATTERN_HOLD_FRAMES = { 2, 2, 2 }",
            "PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }",
        ):
            self.assertIn(line, self.clip)
        self.assertIn("Pickaxe.GRIP_LEAN_OUT_DEG = 0", self.pickaxe)
        self.assertIn("Pickaxe.GRIP_LEAN_FORWARD_DEG = 45", self.pickaxe)
        self.assertIn("Pickaxe.GRIP_FROM_BUTT_M = 0.10", self.pickaxe)
        # The pass 335 fixes touch only the clock tolerance and the power clamp.
        self.assertIn("PickaxeSwing.CLOCK_EPS = 1e-6", self.swing)
        self.assertNotIn("AnimationConstraint", self.hit)
        self.assertNotIn("BlockyBody", self.hit)

    # Round 13
    def test_round13_hit_is_separate_from_the_visual_pick_head(self) -> None:
        for forbidden in ("HG_Head", "headEnd", "pickHead", "PickHead", "HeadContact"):
            self.assertNotIn(forbidden, self.mining, forbidden + " must not drive the hit")
        nearest = self.mining[self.mining.index("local function nearestSeam"):
                              self.mining.index("local function refuse")]
        self.assertIn("local eye = root.Position", nearest)
        self.assertNotIn("Handle", nearest)
        strike = self.mining[self.mining.index("function PhysicalMining.strike"):]
        self.assertNotIn("handle", strike.lower())
        self.assertNotIn("Right Arm", strike)
        self.assertIn('character:SetAttribute("HG_Head" .. label, headEnd)', self.swing)
        self.assertIn("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertIn("if state.fired then", self.swing)

    # Round 14
    def test_round14_client_one_hit_path_and_pattern(self) -> None:
        out = _run_module(r'''
local function near(a, b) return math.abs(a - b) < 1e-9 end
local dt = 1 / 30
local state = PickaxeClip.newPattern()
local seq = {}
for click = 1, 4 do
    local action, stage = PickaxeClip.patternTap(state)
    assert(action == "start", "click " .. click .. " starts")
    table.insert(seq, stage)
    local busy, busyStage = PickaxeClip.patternTap(state)
    assert(busy == "ignore" and busyStage == stage, "second tap during swing ignored")
    local ends = 0
    for frame = 1, 20 do
        local step = PickaxeClip.patternStep(state, dt)
        if step == "end" then
            ends += 1
            assert(frame == 20, "swing ends frame 20")
        end
    end
    assert(ends == 1, "one end per click")
end
assert(seq[1] == 1 and seq[2] == 2 and seq[3] == 3 and seq[4] == 1, "pattern 1,2,3,1")
for stage = 1, 3 do
    local row = PickaxeClip.strike(stage)
    assert(row.contactFrame == 7 and near(row.contactTime, 7 / 30), "stage " .. stage .. " contact frame 7")
end
assert(near(PickaxeClip.sampleStrikeR6(1, 7 / 30).frame, 7), "sample at 7/30 is frame 7")
local s2 = PickaxeClip.newPattern()
assert(PickaxeClip.patternTap(s2) == "start", "one click starts")
for _ = 1, 20 do PickaxeClip.patternStep(s2, dt) end
assert(s2.nextStage == 2, "next click is stage 2")
local reset = "idle"
for _ = 1, 31 do
    local a = PickaxeClip.patternStep(s2, dt)
    if a == "reset" then reset = a end
end
assert(reset == "reset" and s2.nextStage == 1, "1.0 s pause resets to stage 1")
print("R14_OK")
''')
        self.assertIn("R14_OK", out)
        self.assertIn("local action, stage = PickaxeClip.patternTap(pattern)", self.client)
        self.assertIn("startStrike(stage)", self.client)
        self.assertIn("local sent = false", self.client)
        self.assertIn("if sent then", self.client)
        self.assertIn("sent = true", self.client)
        self.assertIn("swingArm(function()", self.client)
        self.assertLess(self.client.index("swingArm(function()"), self.client.index("ev:FireServer(aim)"))
        self.assertIn("local function liveSwingRemote()", self.client)
        self.assertIn('ev:FireServer(aim)', self.client)
        self.assertIn("PickaxeClip.PATTERN_SWING_FRAMES = 20", self.clip)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.CONTACT_TIME = 7 / 30", self.clip)

    # Round 15
    def test_round15_pass334_study_numbers_are_reproduced(self) -> None:
        # Raw row 7 target to seam hit: torso target (lateral 0.802, up 0.64-2.9444, ahead 2.87)
        # against the old standoff seam torso (right 0.802, up -0.688, ahead 5.520).
        target = (0.802, 0.64 - 2.9444, 2.87)
        seam = (0.802, -0.688, 5.520)
        raw = math.dist(target, seam)
        self.assertAlmostEqual(3.104, raw, delta=0.01)
        self.assertAlmostEqual(3.034, raw - 0.07, delta=0.01)
        # Seam hit height: proof 5.09 - sole 2.00 = 3.09; calibrated model 2.9444 + 0.04 = 2.984.
        self.assertAlmostEqual(3.09, 5.09 - 2.00, delta=1e-6)
        self.assertAlmostEqual(2.9844, 2.9444 + 0.04, delta=1e-4)
        self.assertAlmostEqual(2.3444, (2.9444 + 0.04) - 0.64, delta=1e-4)
        # Shoulder pivot (1, 0.5, 0) after Rx(8) Ry(30): ahead along facing 0.426, up 0.565.
        p = (1.0, 0.5, 0.0)
        yaw = math.radians(30.0)
        after_yaw = (p[0] * math.cos(yaw) + p[2] * math.sin(yaw), p[1],
                     -p[0] * math.sin(yaw) + p[2] * math.cos(yaw))
        pitch = math.radians(8.0)
        ahead_f = -(after_yaw[1] * math.sin(pitch) + after_yaw[2] * math.cos(pitch))
        up = after_yaw[1] * math.cos(pitch) - after_yaw[2] * math.sin(pitch)
        self.assertAlmostEqual(0.426, ahead_f, delta=0.002)
        self.assertAlmostEqual(0.565, up, delta=0.005)
        self.assertAlmostEqual(2.444, 2.87 - ahead_f, delta=0.002)
        # Max slide radius 2.592 leaves 0.863 vertical room against the 2.444 gap, so crouch ~2.01.
        room = math.sqrt(2.592 ** 2 - 2.444 ** 2)
        self.assertAlmostEqual(0.863, room, delta=0.005)
        below_root = 2.9444 - 0.64
        below_shoulder = below_root + up
        self.assertAlmostEqual(2.006, below_shoulder - room, delta=0.02)
        # At the existing 1.5-stud crouch the separation is 2.80, still outside the 2.592 max slide.
        at_crouch = math.sqrt(2.444 ** 2 + (below_shoulder - 1.5) ** 2)
        self.assertAlmostEqual(2.80, at_crouch, delta=0.01)
        self.assertGreater(at_crouch, 2.592)
        # Locked reach sphere 2.247 (2.592 max slide) stays inside the 2.87 torso target plane.
        r0 = math.sqrt(0.419 ** 2 + 2.057 ** 2 + 0.800 ** 2)
        self.assertAlmostEqual(2.247, r0, delta=0.002)
        self.assertLess(r0, 2.87)
        self.assertLess(2.592, 2.87)
        # Validation against pass 333 baseline and clip target recorded in the study.
        proof = json.loads(text(PROOF))["measured"]
        self.assertEqual(0.64, proof["pick_head_height_above_planted_sole_studs"]["clip_target_contact"])
        self.assertEqual(2.87, proof["pick_head_forward_of_hip_line_studs"]["clip_target_contact"])
        study = text(STUDY)
        self.assertIn("~5.1 studs (5.14)", text(BLOCKER))
        self.assertIn("3.104", study)
        self.assertIn("2.444", study)

    # Round 16
    def test_round16_swing_pose_path_is_unchanged_after_the_clock_fix(self) -> None:
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired then", self.swing)
        self.assertIn("if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then", self.swing)
        self.assertIn("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertIn("state.visiblePose = CFrame.Angles(math.rad(pose.pitch), 0, math.rad(pose.roll))", self.swing)
        self.assertIn("state.rootPose = CFrame.Angles(math.rad(pose.rootPitch), math.rad(pose.twist or 0), 0)", self.swing)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", self.swing)
        self.assertNotIn("live.Transform", self.swing)
        self.assertIn('character:SetAttribute("HG_SwingRootTwist", pose.twist or 0)', self.swing)
        self.assertIn('character:SetAttribute("HG_SwingElbow", pose.elbow or 0)', self.swing)
        self.assertIn('character:SetAttribute("HG_SwingWrist", pose.wrist or 0)', self.swing)
        release = self.swing[self.swing.index("function PickaxeSwing.release(character)"):
                             self.swing.index("function PickaxeSwing.attach(tool, character)")]
        for attr in ("HG_SwingRootTwist", "HG_SwingElbow", "HG_SwingWrist"):
            self.assertIn('character:SetAttribute("%s", nil)' % attr, release)
        self.assertIn("state.rootJoint.C0 = state.rootBaseC0", release)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", release)

    # Round 17
    def test_round17_old_tests_and_harnesses_are_aligned(self) -> None:
        # Every old pinned contact/end line now reads the tolerant form, and no stale pin remains.
        for name in ("test_pickaxe_assets.py", "test_r6_audit_round10.py",
                     "test_pickaxe_grip_swing.py", "test_pickaxe_combo.py",
                     "test_pickaxe_pass333_audit.py", "test_pickaxe_pose_8860.py",
                     "test_pickaxe_forge_hit.py"):
            source = text(ROOT / "scripts" / "test" / name)
            self.assertNotIn(
                "state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired",
                source, name + " still pins the old contact line")
            self.assertNotIn("if state.elapsed >= PickaxeClip.LENGTH then", source,
                             name + " still pins the old end line")
        bare = text(ROOT / "scripts" / "test" / "test_bare_hands.py")
        self.assertIn("PickaxeHitMod", bare)
        first = text(ROOT / "scripts" / "test" / "test_first_two_minutes_audit.py")
        self.assertIn("PickaxeHitMod", first)

    # Round 18
    def test_round18_report_feed_ledger_and_count_mirror(self) -> None:
        report = text(REPORT)
        self.assertIn("PickaxeHit.powerOf", report)
        self.assertIn("CLOCK_EPS", report)
        ledger = text(LEDGER)
        self.assertRegex(ledger, r"\| pickaxe clip 8860 \| \d+ \| Pass 335 ")
        self.assertIn("| TEST ONLY |", ledger[ledger.index("Pass 335 "):][:2000])
        feed = json.loads(text(FEED))
        titles = " ".join(item.get("title", "") for item in feed["features"])
        self.assertIn("Pickaxe audit pass 335", titles)
        not_proven = " ".join(str(item) for item in feed["not_proven"])
        self.assertIn("Pickaxe audit pass 335", not_proven)
        # README and feed count mirrors agree and include the 20 new tests over the 2212 baseline.
        readme = text(README)
        match = re.search(r"#\s*(\d+)\s+tests,\s*stdlib only", readme)
        self.assertIsNotNone(match, "README test count mirror missing")
        mirror = int(match.group(1))
        self.assertGreaterEqual(mirror, 2232)
        feed_checks = " ".join(str(item) for item in feed["checks"])
        self.assertIn("%d Python tests" % mirror, feed_checks)

    # Round 19
    def test_round19_board_heading_keeps_the_claim_and_older_headings(self) -> None:
        board = text(BOARD)
        first = board[board.index("### ["):]
        self.assertTrue(first.splitlines()[0].startswith("### [") and "FROM: " in first.splitlines()[0])
        self.assertTrue(first.splitlines()[2].startswith("**claim holds;"), first.splitlines()[2][:80])
        # Our heading is posted last; later chat landings may sit above it (BUCK or BUFFY),
        # so find the pass 335 block by its own FROM: BUCK heading and topic.
        topics = re.findall(r"^### \[[^\]]+\] FROM: BUCK\n\n(\*\*[^\n]+)$", board, re.M)
        ours = [topic for topic in topics
                if topic.startswith("**claim holds;") and "pickaxe chop audit pass 335" in topic.lower()]
        self.assertEqual(1, len(ours), "the pass 335 board heading must be present once")
        headings = re.findall(r"^### \[[^\]]+\] FROM: [A-Za-z]+$", board, re.M)
        self.assertGreaterEqual(len(headings), 20)
        self.assertIn("claim holds; Forge-style stat-driven pickaxe hit", board)
        self.assertIn("claim holds; movement audit pass 6", board)
        for path in ("SAVE-LOCK.md", "BOARD-BOOFY.md", "plans/BOOFY-CLAIM.md"):
            self.assertTrue((ROOT / path).exists(), path + " must stay in place")

    # Round 20
    def test_round20_closeout_records_open_debt(self) -> None:
        report = text(REPORT)
        self.assertIn("rows 7 and 10", report)
        self.assertIn("OPEN", report)
        self.assertIn("PICKAXE-AUDIT-PASS335", report)
        self.assertIn("New problems", report)
        self.assertIn("test_every_push_posts", report)
        self.assertIn("test_standing_rules", report)
        self.assertIn("No Studio Play", report)
        self.assertIn("Studio Play", report)


if __name__ == "__main__":
    unittest.main()
