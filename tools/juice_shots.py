#!/usr/bin/env python3
"""Take the six pass-160 juice shots in one Studio window, then put everything back.

    python3 tools/juice_shots.py --check     # is the bridge awake? 20 s, one try
    python3 tools/juice_shots.py             # stage, play, six pictures, clean up

What it does, in order, with no decisions left to the caller:

  1. Edit: a fresh pad and a seam built on it at a fixed spot, and the two juice scripts set into the place
     if they are missing.
  2. Play, stand still, and swing on the spot through the game's own swing hook.
  3. Six pictures at fixed delays after the strike, each from a fixed camera position written out below.
  4. Stop, destroy the pad and the seam, and put every shot value back to the real one.
  5. One summary: the six paths, the shot values, and the values put back.

Shot-only values (marked in the summary, never saved, never written to the repo):
  trail lifetime 3.0 s, flash 2.4 s at size 3.2, floating number 3.5 s, banner 4.0 s, aura brightness 2.4,
  a crit forced by MineStr 2 with pick 3, and a rare core forced by Grade 5 on the staged seam.

Nothing is saved and the lock is never taken. Every delay comes from `PickaxeClip`, so a retimed clip moves
the window and the waits with it.
"""
from __future__ import annotations

import argparse
import base64
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
OUT = BETA / "captures" / "p160"
CLIP = SRC / "shared" / "PickaxeClip.luau"
JUICE = SRC / "shared" / "PickaxeJuice.luau"
CLIENT = SRC / "client" / "PickaxeJuiceClient.luau"

PROBE_SECONDS = 20.0
PLAY_SECONDS = 26.0
# the capture tunnel answers about half a second after the frame; printed with every run
CAPTURE_LAG = 0.45

# ---------------------------------------------------------------- fixed stage and cameras

PAD = (4420.0, 11.0, 700.0)          # flat ground away from the town, the pad centre sits 0.5 above it
FACE = (4420.0, 14.2, 699.2)         # the middle of the cut face the player swings at
PLAYER = (4421.8, 15.2, 702.6)       # the character's root, 3.6 studs in front of the face and to its right
SUN = 14                             # clock time: the sun is high and behind every camera below

# name, camera position, look-at position
CAMERAS = [
    ("trail", (4416.2, 15.6, 706.2), (4419.8, 15.0, 702.8)),
    ("flash", (4414.8, 15.4, 704.8), (4420.0, 14.6, 699.6)),
    ("number", (4414.8, 15.7, 704.8), (4420.0, 14.9, 699.6)),
    ("crit", (4414.4, 15.9, 705.2), (4420.0, 15.1, 699.6)),
    ("banner", (4415.4, 16.8, 706.8), (4420.0, 15.8, 699.6)),
    ("aura", (4424.0, 15.6, 704.6), (4422.2, 15.2, 703.0)),
]

# a share of the clip's length after the contact, per picture; the clip owns the seconds
DELAY_SHARE = {"trail": 0.05, "flash": 0.20, "number": 0.40, "crit": 0.25, "banner": 0.30}

SHOT_VALUES = {
    "trailLifetime": 3.0,
    "flashSeconds": 2.4,
    "flashSize": 3.2,
    "numberSeconds": 3.5,
    "bannerSeconds": 4.0,
    "auraBrightness": 2.4,
    "crit": "forced: MineStr 2 with pick 3",
    "rare": "forced: Grade 5 on the staged seam",
}

REAL_VALUES = {
    "trailLifetime": "0.18 to 0.30 by tier",
    "flashSeconds": 0.18,
    "flashSize": 1.6,
    "numberSeconds": 0.7,
    "bannerSeconds": 2.2,
    "auraBrightness": "0.25 to 0.60 by tier",
}


class BridgeDown(RuntimeError):
    """The Studio tunnel did not answer. Nothing was changed."""


class SetupFailed(RuntimeError):
    """The stage or the play session did not come up."""


# ---------------------------------------------------------------- the stage, as Luau

STAGE_EDIT = '''local Lighting = game:GetService("Lighting")
local pad = workspace:FindFirstChild("HG_ShotGround")
if pad then pad:Destroy() end
local nodes = workspace:FindFirstChild("HG_Ore_Shot")
if nodes then nodes:Destroy() end
pad = Instance.new("Part")
pad.Name = "HG_ShotGround"
pad.Size = Vector3.new(80, 1, 80)
pad.Anchored = true
pad.CanCollide = true
pad.Material = Enum.Material.Slate
pad.Color = Color3.fromRGB(132, 128, 120)
pad.CFrame = CFrame.new(PAD_X, PAD_Y + 0.5, PAD_Z)
pad.Parent = workspace
nodes = Instance.new("Folder")
nodes.Name = "HG_Ore_Shot"
nodes.Parent = workspace
local seam = Instance.new("Model")
seam.Name = "ShotSeam"
seam.Parent = nodes
local face = Instance.new("Part")
face.Name = "Cut face"
face.Size = Vector3.new(4.6, 4.2, 0.7)
face.Anchored = true
face.CanCollide = true
face.Material = Enum.Material.Slate
face.Color = Color3.fromRGB(206, 210, 206)
face.CFrame = CFrame.new(FACE_X, FACE_Y, FACE_Z)
face.Parent = seam
local core = Instance.new("Part")
core.Name = "Core"
core.Shape = Enum.PartType.Ball
core.Size = Vector3.new(1.0, 1.0, 1.0)
core.Anchored = true
core.CanCollide = false
core.Material = Enum.Material.Neon
core.Color = Color3.fromRGB(228, 178, 106)
core.CFrame = face.CFrame * CFrame.new(0, 0, -0.6)
core.Parent = seam
local glow = Instance.new("PointLight")
glow.Name = "Glow"
glow.Color = Color3.fromRGB(228, 178, 106)
glow.Brightness = 0.8
glow.Range = 12
glow.Parent = core
for i = 1, 3 do
	local strip = Instance.new("Part")
	strip.Name = "Crack glow"
	strip.Size = Vector3.new(0.12, 2.6, 0.12)
	strip.Anchored = true
	strip.CanCollide = false
	strip.Material = Enum.Material.Neon
	strip.Color = Color3.fromRGB(228, 178, 106)
	strip.CFrame = face.CFrame * CFrame.new((i - 2) * 1.1, 0, 0.36) * CFrame.Angles(0, 0, math.rad((i - 2) * 12))
	strip.Parent = seam
end
seam:SetAttribute("Cavern", true)
seam:SetAttribute("Hits", 3)
seam:SetAttribute("MineStr", 0)
seam:SetAttribute("Stage", 0)
seam:SetAttribute("StageName", "INTACT")
seam:SetAttribute("Spent", false)
seam:SetAttribute("PaidDust", false)
seam:SetAttribute("SeamTier", "timber")
seam:SetAttribute("Grade", 5)
seam:SetAttribute("GradeName", "V")
seam:SetAttribute("BreakTint", Color3.fromRGB(228, 178, 106))
seam:PivotTo(face.CFrame)
Lighting.ClockTime = SUN_HOUR
Lighting.Brightness = 2.4
return string.format("stage ok face %.2f,%.2f,%.2f", face.Position.X, face.Position.Y, face.Position.Z)'''

TEARDOWN_EDIT = '''local pad = workspace:FindFirstChild("HG_ShotGround")
if pad then pad:Destroy() end
local nodes = workspace:FindFirstChild("HG_Ore_Shot")
if nodes then nodes:Destroy() end
return "teardown ok"'''

PLACE_PLAYER = '''local plr = game:GetService("Players"):GetPlayers()[1]
local char = plr and (plr.Character or plr.CharacterAdded:Wait())
local hum = char and char:FindFirstChildOfClass("Humanoid")
if not hum then return "no character" end
char.HumanoidRootPart.CFrame = CFrame.lookAt(Vector3.new(PLAYER_X, PLAYER_Y, PLAYER_Z), Vector3.new(FACE_X, FACE_Y, FACE_Z))
plr:SetAttribute("BETA_Pick", 3)
workspace:SetAttribute("HG_TestHook", true)
task.wait(1.0)
local tool = char:FindFirstChildOfClass("Tool")
if not tool then
	local bp = plr:FindFirstChildOfClass("Backpack")
	if bp then
		for _, c in ipairs(bp:GetChildren()) do
			if c:IsA("Tool") and string.find(c.Name, "Pickaxe") then tool = c break end
		end
		if not tool then tool = bp:FindFirstChildOfClass("Tool") end
	end
end
if not tool then return "no pickaxe in the bag" end
if not char:FindFirstChildOfClass("Tool") then hum:EquipTool(tool) task.wait(1.0) end
-- one more equip cycle, so a client script reloaded after the tool already sat in the hand still sees the tool
local held = char:FindFirstChildOfClass("Tool")
if held then
	hum:UnequipTools()
	task.wait(0.5)
	hum:EquipTool(held)
	task.wait(1.0)
end
char.HumanoidRootPart.CFrame = CFrame.lookAt(Vector3.new(PLAYER_X, PLAYER_Y, PLAYER_Z), Vector3.new(FACE_X, FACE_Y, FACE_Z))
task.wait(0.8)
local now = char:FindFirstChildOfClass("Tool")
local root = char.HumanoidRootPart.Position
return string.format("player at %.2f,%.2f,%.2f holding %s", root.X, root.Y, root.Z, tostring(now and now.Name))'''

# The real trigger: Tool.Activated is what a click runs, so the blow takes the path a player takes. The test
# bindable is used first when it is there, because it is the same function the input binding calls.
SWING = '''-- The client's own gate. The hook is inert unless HG_TestHook is true, and the client reads the attribute on
-- its own workspace, so the shot sets it here as well as on the server.
workspace:SetAttribute("HG_TestHook", true)
local ev = game:GetService("ReplicatedStorage"):FindFirstChild("HG_SwingTest")
if ev then ev:Fire() return "swing hook" end
local ch = game:GetService("Players").LocalPlayer.Character
local tool = ch and ch:FindFirstChildOfClass("Tool")
if not tool then return "no tool in hand" end
tool:Activate()
return "swing activate"'''

CAMERA = '''local cam = workspace.CurrentCamera
cam.CameraType = Enum.CameraType.Scriptable
cam.CFrame = CFrame.lookAt(Vector3.new(CAM_X, CAM_Y, CAM_Z), Vector3.new(LOOK_X, LOOK_Y, LOOK_Z))
return "camera"'''

APPLY_SHOT_VALUES = '''local Juice = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeJuice"))
local c = Juice.CONFIG
c.flashSeconds = FLASH_SECONDS
c.flashSize = FLASH_SIZE
c.numberSeconds = NUMBER_SECONDS
c.bannerSeconds = BANNER_SECONDS
workspace:SetAttribute("HG_ShotValue", true)
local ch = game:GetService("Players").LocalPlayer.Character
local t = ch and ch:FindFirstChildOfClass("Tool")
local h = t and t:FindFirstChild("Handle")
local tr = h and h:FindFirstChild("HG_Slash")
if tr then tr.Lifetime = TRAIL_LIFETIME end
local a = h and h:FindFirstChild("HG_Aura")
if a then a.Brightness = AURA_BRIGHTNESS end
return string.format("shot values on: trail %s, flash %.1f s at %.1f, number %.1f s, banner %.1f s, aura %s",
	tostring(tr and tr.Lifetime), c.flashSeconds, c.flashSize, c.numberSeconds, c.bannerSeconds, tostring(a and a.Brightness))'''

RESTORE_VALUES = '''local Juice = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeJuice"))
local c = Juice.CONFIG
c.flashSeconds = 0.18
c.flashSize = 1.6
c.numberSeconds = 0.7
c.bannerSeconds = 2.2
workspace:SetAttribute("HG_ShotValue", false)
local ch = game:GetService("Players").LocalPlayer.Character
local t = ch and ch:FindFirstChildOfClass("Tool")
local h = t and t:FindFirstChild("Handle")
local tr = h and h:FindFirstChild("HG_Slash")
if tr then tr.Lifetime = 0.2 end
local a = h and h:FindFirstChild("HG_Aura")
if a then a.Brightness = 0.4 end
return "values restored"'''


# ---------------------------------------------------------------- the bridge


class Bridge:
    """Thin wrapper over the Studio tunnel. One try per call: a timeout is a failure, never a retry."""

    def __init__(self, probe_seconds: float = PROBE_SECONDS) -> None:
        self.probe_seconds = probe_seconds
        import beta_bridge

        self._beta = beta_bridge
        self._push = None

    def probe(self) -> str:
        """One call, one answer, from our own Studio. Several Studios may be connected, so the id names it."""
        try:
            self._beta.text("execute_luau", self.probe_seconds, code='return "ok"', datamodel_type="Edit")
            return "Edit"
        except Exception as exc:  # noqa: BLE001
            message = str(exc)
            if "Edit datamodel is not available in Play mode" in message:
                return "Play"
            raise BridgeDown(message[:80]) from exc

    def _text(self, code: str, datamodel: str, timeout: float = 90.0) -> str:
        return self._beta.text("execute_luau", timeout, code=code, datamodel_type=datamodel)

    def edit(self, code: str) -> str:
        return self._text(code, "Edit")

    def server(self, code: str) -> str:
        return self._text(code, "Server")

    def client(self, code: str) -> str:
        return self._text(code, "Client")

    def start_play(self) -> str:
        return self._beta.text("start_stop_play", 180, is_start=True)

    def stop_play(self) -> str:
        return self._beta.text("start_stop_play", 180, is_start=False)

    def capture(self, name: str, camera, look) -> bytes:
        cap = self._beta.call(
            "screen_capture", 90, capture_id="p160_" + name,
            camera_position=list(camera), look_at_position=list(look), datamodel_type="Client",
        )
        for block in cap.get("content") or []:
            if block.get("type") == "image" and block.get("data"):
                data = "".join(ch for ch in block["data"] if ch not in "\n\r\t ")
                return base64.b64decode(data)
        raise RuntimeError("no image in the answer")

    def push(self, place_path: str, source: str, datamodel: str = "Edit") -> str:
        import beta_push

        return beta_push.push(place_path, source, datamodel)

    def sleep(self, seconds: float) -> None:
        time.sleep(seconds)


# ---------------------------------------------------------------- the clip


def clip_times(path: Path = CLIP) -> dict:
    """FPS, contact time and length, read from the clip so a retime moves every wait with it."""
    text = path.read_text(encoding="utf-8")

    def number(pattern: str, fallback: float) -> float:
        found = re.search(pattern, text)
        return float(found.group(1)) if found else fallback

    fps = number(r"PickaxeClip\.FPS = (\d+)", 30.0)
    contact = number(r"PickaxeClip\.CONTACT_TIME = ([\d.]+) / [\d.]+", 12.0) / fps
    length = number(r"PickaxeClip\.LENGTH = ([\d.]+) / [\d.]+", 33.0) / fps
    return {"fps": fps, "contact": contact, "length": length}


def waits(times: dict) -> dict:
    """One wait per picture, in seconds after the swing starts, plus the tunnel's own lag."""
    return {name: times["contact"] + CAPTURE_LAG + share * times["length"] for name, share in DELAY_SHARE.items()}


# ---------------------------------------------------------------- setup helpers


def load_scripts() -> tuple[str, str]:
    return JUICE.read_text(encoding="utf-8"), CLIENT.read_text(encoding="utf-8")


def long_string(source: str) -> tuple[str, str]:
    level = 1
    while ("]" + "=" * level + "]") in source:
        level += 1
    return "[" + "=" * level + "[", "]" + "=" * level + "]"


# The place runs whatever copies it holds. A shot of the swing is worthless on a stale copy, so the command
# installs the sources it is about to photograph, into Edit, without a save.
SOURCES = [
    ("ReplicatedStorage.Shared.PickaxeClip", "src/shared/PickaxeClip.luau"),
    ("ReplicatedStorage.Shared.PickaxeSwing", "src/shared/PickaxeSwing.luau"),
    ("ReplicatedStorage.Shared.PickaxeIK", "src/shared/PickaxeIK.luau"),
    ("ReplicatedStorage.Shared.PickaxeMotorChain", "src/shared/PickaxeMotorChain.luau"),
    ("ReplicatedStorage.Shared.PickaxeJuice", "src/shared/PickaxeJuice.luau"),
    ("ServerScriptService.BetaServer.PhysicalMining", "src/server/PhysicalMining.luau"),
    ("StarterPlayer.StarterPlayerScripts.BetaClient.MineLifeClient", "src/client/MineLifeClient.luau"),
    ("StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeJuiceClient", "src/client/PickaxeJuiceClient.luau"),
]


def push_sources(bridge, log=print) -> str:
    pushed = 0
    for place_path, repo_path in SOURCES:
        source = (SRC / repo_path.split("src/", 1)[1]).read_text(encoding="utf-8")
        bridge.push(place_path, source)
        pushed += 1
    log(f"sources pushed: {pushed} files")
    return f"{pushed} files"


def ensure_scripts(bridge) -> str:
    """The two sources must be in the place. Missing parts are made and pushed; nothing is saved."""
    juice, client = load_scripts()
    check = bridge.edit('''local shared = game:GetService("ReplicatedStorage"):FindFirstChild("Shared")
local mod = shared and shared:FindFirstChild("PickaxeJuice")
local client = game:GetService("StarterPlayer"):FindFirstChild("StarterPlayerScripts"):FindFirstChild("BetaClient")
local cl = client and client:FindFirstChild("PickaxeJuiceClient")
return string.format("%s %s", tostring(mod ~= nil), tostring(cl ~= nil))''')
    if check.strip() == "true true":
        return "both in place"
    body, tail = long_string(juice)
    make = f'''local shared = game:GetService("ReplicatedStorage"):FindFirstChild("Shared")
if not shared then return "no Shared" end
local mod = shared:FindFirstChild("PickaxeJuice")
if not mod then mod = Instance.new("ModuleScript") mod.Name = "PickaxeJuice" mod.Parent = shared end
mod.Source = {body}
{juice}
{tail}
local client = game:GetService("StarterPlayer"):FindFirstChild("StarterPlayerScripts"):FindFirstChild("BetaClient")
if not client then return "no BetaClient" end
local cl = client:FindFirstChild("PickaxeJuiceClient")
if not cl then cl = Instance.new("LocalScript") cl.Name = "PickaxeJuiceClient" cl.Parent = client end
cl.Source = {body}
{client}
{tail}
return "both pushed"'''
    return bridge.edit(make)


def wait_for_edit(bridge, log=print, limit: float = 90.0, step: float = 5.0) -> str:
    """A Play left running by an earlier session blocks every Edit write. Ask for a stop, then wait for Edit."""
    waited = 0.0
    while waited <= limit:
        try:
            if bridge.probe() == "Edit":
                log(f"edit up after {waited:.0f} s")
                return "edit"
        except BridgeDown:
            raise
        if waited == 0.0:
            try:
                bridge.stop_play()
            except Exception:  # noqa: BLE001 - the stop is a request, not a promise
                pass
        bridge.sleep(step)
        waited += step
    raise SetupFailed(f"Edit did not open in {limit:.0f} s")


def wait_for_play(bridge, log=print, limit: float = 120.0, step: float = 5.0) -> str:
    """Play takes a few seconds to stand up. Wait for the client to answer, bounded, then give up clearly."""
    waited = 0.0
    while waited <= limit:
        try:
            bridge.client('return "awake"')
            log(f"play up after {waited:.0f} s")
            return "up"
        except Exception:  # noqa: BLE001 - the client datamodel is simply not there yet
            bridge.sleep(step)
            waited += step
    raise SetupFailed(f"play did not come up in {limit:.0f} s")


def reload_client(bridge) -> str:
    """Fresh CONFIG and fresh connections on the running player, so a restarted server cannot leave it deaf."""
    _, client = load_scripts()
    body, tail = long_string(client)
    code = f'''local plr = game:GetService("Players").LocalPlayer
local ps = plr:FindFirstChild("PlayerScripts")
if not ps then return "no PlayerScripts" end
local old = ps:FindFirstChild("PickaxeJuiceClient")
if old then old:Destroy() end
local sc = Instance.new("LocalScript")
sc.Name = "PickaxeJuiceClient"
sc.Source = {body}
{client}
{tail}
sc.Parent = ps
return "client reloaded"'''
    return bridge.client(code)


# ---------------------------------------------------------------- the run


def run(bridge, out_dir: Path = OUT, log=print) -> dict:
    """Take the six pictures. Returns a summary; always puts the stage and the values back."""
    out_dir.mkdir(parents=True, exist_ok=True)
    times = clip_times()
    wait = waits(times)
    log(f"clip: contact {times['contact']:.4f} s, length {times['length']:.4f} s, lag {CAPTURE_LAG:.2f} s")
    log("shot-only values: " + ", ".join(f"{k}={v}" for k, v in SHOT_VALUES.items()))

    paths: list[str] = []
    failed: list[str] = []
    summary = {
        "paths": paths,
        "failed": failed,
        "shot": dict(SHOT_VALUES),
        "restored": dict(REAL_VALUES),
        "times": times,
        "scripts": "unknown",
    }

    stage = STAGE_EDIT
    stage = stage.replace("PAD_X", str(PAD[0])).replace("PAD_Y", str(PAD[1])).replace("PAD_Z", str(PAD[2]))
    stage = stage.replace("FACE_X", str(FACE[0])).replace("FACE_Y", str(FACE[1])).replace("FACE_Z", str(FACE[2]))
    stage = stage.replace("SUN_HOUR", str(SUN))
    placed = PLACE_PLAYER.replace("PLAYER_X", str(PLAYER[0])).replace("PLAYER_Y", str(PLAYER[1])).replace("PLAYER_Z", str(PLAYER[2]))
    placed = placed.replace("FACE_X", str(FACE[0])).replace("FACE_Y", str(FACE[1])).replace("FACE_Z", str(FACE[2]))
    values = APPLY_SHOT_VALUES
    values = values.replace("FLASH_SIZE", str(SHOT_VALUES["flashSize"])).replace("FLASH_SECONDS", str(SHOT_VALUES["flashSeconds"]))
    values = values.replace("NUMBER_SECONDS", str(SHOT_VALUES["numberSeconds"])).replace("BANNER_SECONDS", str(SHOT_VALUES["bannerSeconds"]))
    values = values.replace("TRAIL_LIFETIME", str(SHOT_VALUES["trailLifetime"])).replace("AURA_BRIGHTNESS", str(SHOT_VALUES["auraBrightness"]))

    def shoot(name: str, camera, look) -> None:
        try:
            data = bridge.capture(name, camera, look)
            path = out_dir / (name + ".png")
            path.write_bytes(data)
            paths.append(str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path))
            log(f"  {name}: {len(data)} bytes")
        except Exception as exc:  # noqa: BLE001
            failed.append(name)
            log(f"  {name}: FAILED {str(exc)[:60]}")

    def place_camera(name: str) -> None:
        camera, look = next((c, l) for n, c, l in CAMERAS if n == name)
        code = CAMERA.replace("CAM_X", str(camera[0])).replace("CAM_Y", str(camera[1])).replace("CAM_Z", str(camera[2]))
        code = code.replace("LOOK_X", str(look[0])).replace("LOOK_Y", str(look[1])).replace("LOOK_Z", str(look[2]))
        bridge.client(code)

    def swing_and_shoot(name: str) -> None:
        bridge.client(SWING)
        bridge.sleep(max(wait[name] - CAPTURE_LAG, 0.0))
        place_camera(name)
        shoot(name, *next((c, l) for n, c, l in CAMERAS if n == name))

    try:
        wait_for_edit(bridge, log)
        answer = bridge.edit(stage)
        if not str(answer).startswith("stage ok"):
            raise SetupFailed(str(answer)[:120])
        summary["scripts"] = ensure_scripts(bridge)
        summary["sources"] = push_sources(bridge, log)
        bridge.start_play()
        bridge.sleep(8.0)
        wait_for_play(bridge, log)
        log(reload_client(bridge)[:60])
        bridge.sleep(1.5)
        log(bridge.server(placed)[:60])
        log(bridge.client(values)[:120])

        # 1 the aura, with the pick in hand and nothing swinging
        place_camera("aura")
        shoot("aura", *next((c, l) for n, c, l in CAMERAS if n == "aura"))

        # 2 the strike: trail, flash, number
        swing_and_shoot("trail")
        swing_and_shoot("flash")
        swing_and_shoot("number")

        # 3 the crit: MineStr 2 with pick 3 makes the next blow take two points
        bridge.server('local m = workspace:FindFirstChild("ShotSeam", true) m:SetAttribute("MineStr", 2) m:SetAttribute("Hits", 9) return "crit armed"')
        swing_and_shoot("crit")

        # 4 the rare banner: a forced Grade 5 core from the drop event the break already fires
        bridge.server('local m = workspace:FindFirstChild("ShotSeam", true) local n = m:GetAttribute("MineStr") or 0 m:SetAttribute("Hits", n + 1) m:SetAttribute("Grade", 5) return "rare armed"')
        swing_and_shoot("banner")
    finally:
        try:
            log(str(bridge.client(RESTORE_VALUES))[:60])
            log(str(reload_client(bridge))[:60] + " (real profile back on the handle)")
        except Exception as exc:  # noqa: BLE001
            log("restore failed on the running game: " + str(exc)[:60])
        try:
            bridge.stop_play()
        except Exception as exc:  # noqa: BLE001
            log("stop failed: " + str(exc)[:60])
        for _ in range(3):
            try:
                log(str(bridge.edit(TEARDOWN_EDIT))[:40])
                break
            except Exception as exc:  # noqa: BLE001
                log("teardown retry: " + str(exc)[:40])
                bridge.sleep(4)
    return summary


def print_summary(summary: dict, log=print) -> None:
    log("")
    log("PASS 160 SHOTS")
    for path in summary["paths"]:
        log("  picture " + path)
    for name in summary["failed"]:
        log("  FAILED " + name)
    log("  shot-only: " + ", ".join(f"{k}={v}" for k, v in summary["shot"].items()))
    log("  real values put back: " + ", ".join(f"{k}={v}" for k, v in summary["restored"].items()))
    log(f"  clip: contact {summary['times']['contact']:.4f} s, length {summary['times']['length']:.4f} s")
    log("  scripts in the place: " + str(summary["scripts"]) + ", sources " + str(summary.get("sources", "?")))
    for line in summary.get("console") or []:
        log("  console: " + line[:180])
    log("  nothing saved, no lock taken")


def main(argv=None, bridge_factory=Bridge, out_dir: Path = OUT) -> int:
    parser = argparse.ArgumentParser(description="take the six pass-160 juice shots in one window")
    parser.add_argument("--check", action="store_true", help="only ask the bridge; exit 3 if it is down")
    args = parser.parse_args(argv)

    bridge = bridge_factory()
    try:
        state = bridge.probe()
    except BridgeDown:
        print("bridge down")
        return 3
    print(f"bridge up ({state})")
    if args.check:
        return 0

    try:
        summary = run(bridge, out_dir)
        try:
            console = str(bridge._beta.text("get_console_output", 60))
            lines = [line for line in console.splitlines() if "[Mining]" in line or "[Swing]" in line]
            summary["console"] = lines[-12:]
        except Exception:  # noqa: BLE001
            summary["console"] = []
    except SetupFailed as exc:
        print(f"setup failed: {exc}")
        return 2
    except Exception as exc:  # noqa: BLE001 - one line, not a traceback: the stage was torn down already
        print(f"run failed: {str(exc)[:400]}")
        return 2
    print_summary(summary)
    return 1 if summary["failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
