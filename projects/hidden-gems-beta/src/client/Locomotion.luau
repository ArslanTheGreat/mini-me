--!nonstrict
-- StarterPlayerScripts/BetaClient/Locomotion (ModuleScript, started by BetaClientLink)
-- Pass 145: this is a module now, not a LocalScript. A LocalScript added to the open place did not start on a
-- play start until it was disabled and enabled once (proved with a probe script on 13 Dec 2026), and a player
-- who joins without it walks with no animation at all. BetaClientLink has always run on join, so it requires
-- this module and the module starts itself when it is required. Nothing else changed.
--
-- Pass 144: the player's locomotion set, all R15, one style. Idle, walk, run, jump and fall come from
-- `Shared/LocomotionSet` (Roblox's own R15 defaults, used by id) and this one module owns them.
--
-- WHY ONE OWNER
--   The character's own `Animate` script was replaced by the engine's default clips and never confirmed to
--   run on this rig (the rig spawns with `AnimationConstraint` joints). Two writers would fight: this module
--   disables `Animate` and plays exactly one track at a time, so the state on screen is the state in the log.
--
-- WHAT THE OWNER KEEPS
--   Third person only (no first-person zoom), walk 18 and sprint 26 from `Config`, Shift to sprint. The
--   playback rate per clip is in `LocomotionSet.RATE`, measured in Play so the planted foot meets the ground.
--
-- THE PROOF NUMBERS
--   `player.HG_MoveState` is the clip that is playing, `HG_MoveClip` its id, `HG_MoveLength` its length, and
--   `HG_MoveCycles` counts full walk or run cycles, so a Play read can give the stride in studs.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
player:SetAttribute("HG_MoveStarted", os.clock())
print("[Move] start")
player:SetAttribute("HG_MoveStage", 1)
local Set = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("LocomotionSet"))
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
player:SetAttribute("HG_MoveStage", 2)

local Locomotion = {}

local FADE = 0.12
local MOVE_SPEED = 1.5 -- studs per second: below this the character is standing
local tracks = {}
local current = nil
local humanoid = nil
local root = nil
local animator = nil
local cycles = { walk = 0, run = 0 }

local function report()
	if not humanoid then
		return
	end
	player:SetAttribute("HG_MoveState", current)
	player:SetAttribute("HG_MoveCycles", (cycles.walk or 0) + (cycles.run or 0))
	player:SetAttribute("HG_MoveWalkSpeed", humanoid.WalkSpeed)
	player:SetAttribute("HG_MoveJump", humanoid.UseJumpPower and humanoid.JumpPower or humanoid.JumpHeight)
end

local function build(char): boolean
	humanoid = char:FindFirstChildOfClass("Humanoid")
	root = char:FindFirstChild("HumanoidRootPart")
	if not humanoid or not root then
		return false
	end
	animator = humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		animator = Instance.new("Animator")
		animator.Parent = humanoid
	end
	-- one writer: the character's own Animate script would play a second, different set. Disabling it stops
	-- its script but not the tracks it already started, so those are stopped here too (Pass 144: three
	-- tracks were live at once, two of them not ours).
	local animate = char:FindFirstChild("Animate")
	if animate and animate:IsA("BaseScript") then
		animate.Disabled = true
	end
	for _, live in ipairs(animator:GetPlayingAnimationTracks()) do
		live:Stop(0.1)
	end
	tracks = {}
	current = nil
	cycles = { walk = 0, run = 0 }
	-- PASS 177: this module no longer loads or plays a clip. `MovePoseRunner.clips` is the one loader in the place,
	-- because two loaders made every still a blend. What stays here is the speed, the sprint read and the state.
	local loaded = 0
	for _, name in ipairs({}) do
		local id = Set.IDS[name]
		local animation = Instance.new("Animation")
		animation.Name = "HG_" .. name
		animation.AnimationId = "rbxassetid://" .. tostring(id)
		local ok, track = pcall(function()
			return animator:LoadAnimation(animation)
		end)
		if ok and track and track.Length > 0 then
			track.Priority = Set.PRIORITY[name]
			track.Looped = Set.LOOPED[name]
			tracks[name] = track
			loaded += 1
			if name == "walk" or name == "run" then
				track.DidLoop:Connect(function()
					cycles[name] += 1
					report()
				end)
			end
		end
		print(string.format("[Move] %s %d: %s", name, id, (ok and track and track.Length > 0)
			and string.format("%.3f s, rate %.2f", track.Length, Set.RATE[name]) or "no clip"))
	end
	player:SetAttribute("HG_MoveClips", loaded)
	print(string.format("[Move] %s: %d of %d clips, walk %d, sprint %d", Set.NAME, loaded, #Set.ORDER,
		Config.walkSpeed or 18, Config.sprintSpeed or 26))
	return loaded > 0
end

local function play(name: string)
	-- PASS 177: nothing is played here. `MovePoseRunner` owns every locomotion track.
	player:SetAttribute("HG_MoveWanted", name)
	return
	if current == name then
		return
	end
	local track = tracks[name]
	if not track then
		return
	end
	for other, t in pairs(tracks) do
		if other ~= name then
			t:Stop(FADE)
		end
	end
	track:Play(FADE, 1, Set.RATE[name] or 1)
	current = name
	report()
end

local function wanted(): string
	if not humanoid then
		return "idle"
	end
	local state = humanoid:GetState()
	if state == Enum.HumanoidStateType.Dead then
		return "idle"
	end
	if state == Enum.HumanoidStateType.Jumping then
		return "jump"
	end
	if state == Enum.HumanoidStateType.Freefall then
		return "fall"
	end
	local speed = root.AssemblyLinearVelocity.Magnitude
	local moving = humanoid.MoveDirection.Magnitude > 0.1 or speed > MOVE_SPEED
	if moving then
		local sprint = player:GetAttribute("HG_Sprint") == true or humanoid.WalkSpeed >= ((Config.sprintSpeed or 26) - 1)
		return sprint and "run" or "walk"
	end
	return "idle"
end

local function watch(char)
	-- Pass 145: a fault here used to kill the thread with no trace on the client. Every step now reports
	-- itself in an attribute and a fault is caught, so a join can be checked without the console.
	player:SetAttribute("HG_MoveStage", 3)
	char:WaitForChild("Humanoid", 15)
	char:WaitForChild("HumanoidRootPart", 15)
	player:SetAttribute("HG_MoveStage", 4)
	-- Pass 145: the first build can run before the rig is ready to load clips (0 of 5), and the old code
	-- then stopped for good with no state. Try five times, a half second apart, and keep whatever loads.
	local ready = false
	for attempt = 1, 5 do
		ready = build(char)
		if ready then
			break
		end
		player:SetAttribute("HG_MoveStage", 4 + attempt)
		task.wait(0.5)
	end
	print("[Move] watching " .. char.Name .. (if ready then "" else " with no clips yet"))
	report()
	play("idle")
	humanoid.StateChanged:Connect(function()
		play(wanted())
	end)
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
	local animate = char:FindFirstChild("Animate")
	if animate and animate:IsA("BaseScript") then
		animate.Disabled = true
	end
	task.wait(0.3)
	runWatch(char)
end)

-- one tick, cheap: the state is written only when it changes
RunService.Heartbeat:Connect(function()
	if not humanoid or not humanoid.Parent or not root or not root.Parent then
		return
	end
	play(wanted())
end)

Locomotion.tracks = tracks
Locomotion.state = function()
	return current
end

return Locomotion
