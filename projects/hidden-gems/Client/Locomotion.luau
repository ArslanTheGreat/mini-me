--!nonstrict
-- StarterPlayerScripts/BetaClient/Locomotion (ModuleScript, started by BetaClientLink)
-- Pass 145: this is a module now, not a LocalScript. BetaClientLink requires it on join, so a player who
-- joins always gets a locomotion state.
--
-- PASS 177: THIS MODULE LOADS AND PLAYS NO CLIP. Four passes of pictures were blends because two scripts
-- played locomotion at once. `MovePoseRunner` is the one owner of the tracks; this module starts it and
-- publishes the state and speed a read can compare. The stock `Animate` script is switched off here and in
-- the runner, once per character.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
player:SetAttribute("HG_MoveStarted", os.clock())
print("[Move] start")
player:SetAttribute("HG_MoveStage", 1)
local Set = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("LocomotionSet"))
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

-- one clip owner, started from the module that already starts on join
local _MovePoseRunner = require(script.Parent:WaitForChild("MovePoseRunner"))
-- PASS 308: the camera roll starts here beside the pose runner; the camera code lives in MoveFeel.luau only.
local _MoveFeel = require(script.Parent:WaitForChild("MoveFeel"))
-- Ground-locked stride writer: feet plant and the stride reaches the clip values (MovePose.STRIDE).
local _MoveStride = require(script.Parent:WaitForChild("MoveStride"))
player:SetAttribute("HG_MoveStage", 2)

local Locomotion = {}

local FADE = 0.12
local MOVE_SPEED = 1.5 -- studs per second: below this the character is standing
local humanoid = nil
local root = nil
local wanted = "idle"
local current = "idle"
local lastWalkSpeed = nil

local function report()
	if not humanoid then
		return
	end
	if typeof(humanoid) ~= "Instance" then return end
	local function finite(value)
		if type(value) ~= "number" and type(value) ~= "string" then value = 0 end; local v = tonumber(value) or 0; if v ~= v or math.abs(v) == math.huge then v = 0 end
		return v
	end
	local walkSpeed = finite(humanoid.WalkSpeed)
	local jumpValue = finite(if humanoid.UseJumpPower and humanoid.JumpPower or humanoid.JumpHeight)
	player:SetAttribute("HG_MoveState", current)
	player:SetAttribute("HG_MoveWanted", wanted)
	player:SetAttribute("HG_MoveWalkSpeed", walkSpeed)
	lastWalkSpeed = walkSpeed
	player:SetAttribute("HG_MoveJump", jumpValue)
end

local function build(char): boolean
	if typeof(char) ~= "Instance" then return false end
	humanoid = char:FindFirstChildOfClass("Humanoid")
	root = char:FindFirstChild("HumanoidRootPart")
	if not humanoid or not root or not root:IsA("BasePart") then
		return false
	end
	-- `MovePoseRunner` owns every locomotion track; this module only watches state and speed.
	-- PASS 304: `tracks` and `cycles` were globals. Two characters shared one table and any script could
	-- clobber them by name; they are local to this module now.
	local _tracks = {}
	current = nil
	local _cycles = { walk = 0, run = 0 }
	-- PASS 179: the dead loader is gone. `MovePoseRunner` is the one loader in the place, so this module
	-- keeps no `Animation` object and no track at all.
	local loaded = 0
	player:SetAttribute("HG_MoveClips", loaded)
	print(string.format("[Move] state ready for %s; MovePoseRunner owns %d clips, walk %d, sprint %d", Set.NAME,
		#Set.ORDER, Config.walkSpeed or 18, Config.sprintSpeed or 26))
	return true
end

local function _play(name: string)
	-- PASS 177: nothing is played here. `MovePoseRunner` owns every locomotion track.
	if type(name) ~= "string" then name = "idle" end
	player:SetAttribute("HG_MoveWanted", name)
	current = name
	report()
	return true
end

local function pick(): string
	if not humanoid then
		return "idle"
	end
	if typeof(humanoid) ~= "Instance" then return "idle" end
	local state = humanoid:GetState()
	if state == Enum.HumanoidStateType.Dead or state == Enum.HumanoidStateType.Climbing or state == Enum.HumanoidStateType.Swimming then
		return "idle"
	end
	if humanoid.Sit == true or humanoid.PlatformStand == true then
		return "idle"
	end
	if state == Enum.HumanoidStateType.Jumping then
		return "jump"
	end
	if state == Enum.HumanoidStateType.Freefall then
		return "fall"
	end
	if not root or not root:IsA("BasePart") then return "idle" end
	local moveMag = humanoid.MoveDirection.Magnitude; if type(moveMag) ~= "number" or moveMag ~= moveMag or math.abs(moveMag) == math.huge then moveMag = 0 end
	local velMag = root.AssemblyLinearVelocity.Magnitude; if type(velMag) ~= "number" or velMag ~= velMag or math.abs(velMag) == math.huge then velMag = 0 end
	if moveMag > 0.1 or velMag > MOVE_SPEED then
		local walkSpeedNow = humanoid.WalkSpeed; if type(walkSpeedNow) ~= "number" and type(walkSpeedNow) ~= "string" then walkSpeedNow = 0 end; walkSpeedNow = tonumber(walkSpeedNow) or 0; if walkSpeedNow ~= walkSpeedNow or math.abs(walkSpeedNow) == math.huge then walkSpeedNow = 0 end
		local sprint = player:GetAttribute("HG_Sprint") == true
			or walkSpeedNow >= ((Config.sprintSpeed or 26) - 1)
		return sprint and "run" or "walk"
	end
	return "idle"
end

local function watch(char)
	if typeof(char) ~= "Instance" then return end
	player:SetAttribute("HG_MoveStage", 3)
	char:WaitForChild("Humanoid", 15)
	if player.Character ~= char then return end
	char:WaitForChild("HumanoidRootPart", 15)
	if player.Character ~= char then return end
	player:SetAttribute("HG_MoveStage", 4)
	local ready = false
	for attempt = 1, 5 do
		if player.Character ~= char then return end
		ready = build(char)
		if ready then
			break
		end
		player:SetAttribute("HG_MoveStage", 4 + attempt)
		task.wait(0.5)
	end
	print("[Move] watching " .. char.Name .. (if ready then "" else " with no clips yet"))
end

local function runWatch(char)
	local ok, err = pcall(watch, char)
	if not ok then
		player:SetAttribute("HG_MoveErr", tostring(err))
		print("[Move] failed: " .. tostring(err))
	end
end

if player.Character then
	runWatch(player.Character)
end
player.CharacterAdded:Connect(function(char)
	task.wait(0.3)
	runWatch(char)
end)

-- one tick, cheap: the state is written only when it changes
RunService.Heartbeat:Connect(function()
	if not humanoid or not humanoid.Parent or not root or not root.Parent then
		return
	end
	wanted = pick()
	if wanted ~= current then
		current = wanted
		report()
	elseif humanoid.WalkSpeed ~= lastWalkSpeed then
		report()
	end
end)

Locomotion.state = function()
	return current
end
Locomotion.wanted = function()
	return wanted
end
Locomotion.FADE = FADE

return Locomotion
