--!strict
-- One owner for camera feel. The default Roblox camera stays in charge of movement;
-- this module only adds a speed lens, a short shake, a hit-stop hold and the dramatic
-- framing beat for a rare find. It yields to the cutscene controller, which owns the
-- camera while a cutscene runs, and it restores every value it changed.
--
-- No reward, roll or save reads this module.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared") :: Folder
local Showcase = require(Shared:WaitForChild("Showcase"))

local player = Players.LocalPlayer

local ActionCamera = {}

local started = false
local connection: RBXScriptConnection? = nil
local baseFov = 70
local currentFov = 70
local crewFadeAccum = 0
local crewFolder: Folder? = nil
local crewDecalBase: { [Instance]: number } = {}
local fovKickUntil = 0
local fovKickAmount = 0
local zoomFov: number? = nil

type Shake = {
	amplitude: number,
	duration: number,
	frequency: number,
	started: number,
}

local shake: Shake? = nil
local freezeUntil = 0
local freezeToken = 0

type Focus = {
	target: Vector3,
	duration: number,
	started: number,
}

local focus: Focus? = nil
local cameraGuard: RBXScriptConnection? = nil
local savedType: Enum.CameraType? = nil
local savedCFrame: CFrame? = nil
local savedFov: number? = nil

local function camera(): Camera?
	return workspace.CurrentCamera
end

local function reduced_motion(): boolean
	return GuiService.ReducedMotionEnabled
end

local function busy(): boolean
	return player:GetAttribute("CutsceneActive") == true
end

-- The player stays in third person at all times, for every input type. `CameraMode` is the
-- one property that can snap the view into the character's head, so it is held at Classic,
-- and the near zoom is floored so the lens can never reach the head. With both in place,
-- right-mouse hold and drag orbits around the character instead of switching view mode, and
-- a touch drag or a gamepad stick does the same thing.
local MIN_ZOOM = 4
local MAX_ZOOM = 96

local function hold_third_person(): ()
	-- These two limits live on the Player, not on the Camera. Floors, not assignments: a
	-- player who chose a wider view keeps it.
	if player.CameraMinZoomDistance < MIN_ZOOM then
		player.CameraMinZoomDistance = MIN_ZOOM
	end
	if player.CameraMaxZoomDistance < MAX_ZOOM then
		player.CameraMaxZoomDistance = MAX_ZOOM
	end
	if player.CameraMode ~= Enum.CameraMode.Classic then
		player.CameraMode = Enum.CameraMode.Classic
	end
end

local function restore_camera(cam: Camera): ()
	if savedCFrame then
		cam.CFrame = savedCFrame
	end
	if savedFov then
		cam.FieldOfView = savedFov
	end
	if savedType then
		cam.CameraType = savedType
	end
	savedType = nil
	savedCFrame = nil
	savedFov = nil
end

-- A crew member that walks between the lens and the player would fill the frame with
-- a head. Fade the crew locally when the camera is close; the server model is untouched.
local function fade_crew(delta: number): ()
	crewFadeAccum += delta
	if crewFadeAccum < 0.1 then
		return
	end
	crewFadeAccum = 0
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end
	-- A cinematic frames the crew on purpose; do not dissolve them there.
	if player:GetAttribute("CutsceneActive") == true then
		return
	end
	if not crewFolder or not crewFolder.Parent then
		local world = workspace:FindFirstChild("HiddenGemsWorld")
		local found = world and world:FindFirstChild("MineCrew")
		crewFolder = if found and found:IsA("Folder") then found else nil
	end
	if not crewFolder then
		return
	end
	local camPos = cam.CFrame.Position
	for _, model in crewFolder:GetChildren() do
		if model:IsA("Model") then
			-- The pivot sits at the feet. A tall rig can put its head on the lens while
			-- the pivot is many studs away, so measure the nearest body part instead.
			local nearest = math.huge
			for _, part in model:GetDescendants() do
				if part:IsA("BasePart") then
					local d = (part.Position - camPos).Magnitude
					if d < nearest then
						nearest = d
					end
				end
			end
			local alpha = math.clamp((14 - nearest) / 3, 0, 1)
			for _, part in model:GetDescendants() do
				if part:IsA("BasePart") then
					part.LocalTransparencyModifier = alpha
				elseif part:IsA("Decal") or part:IsA("Texture") then
					-- LocalTransparencyModifier hides the body but not the face decal.
					local base = crewDecalBase[part]
					if base == nil then
						base = part.Transparency
						crewDecalBase[part] = base
					end
					part.Transparency = base + alpha * (1 - base)
				elseif part:IsA("BillboardGui") then
					part.Enabled = alpha < 0.5
				end
			end
		end
	end
end

local function begin_scriptable(cam: Camera): ()
	if not savedCFrame then
		savedCFrame = cam.CFrame
		savedType = cam.CameraType
		savedFov = cam.FieldOfView
		cam.CameraType = Enum.CameraType.Scriptable
	end
end

local function focus_pose(target: Vector3, t: number): CFrame
	-- A gentle push-in with a 40 degree arc. The player keeps their place; only the
	-- lens moves, so the reveal never touches a reward or a cooldown.
	local ease = 1 - (1 - math.clamp(t, 0, 1)) ^ 3
	local angle = math.rad(20 + ease * 40)
	local radius = 24 - ease * 7
	local height = 8 - ease * 2
	return CFrame.lookAt(
		target + Vector3.new(math.cos(angle) * radius, height, math.sin(angle) * radius),
		target + Vector3.new(0, 1.2, 0)
	)
end

local RELEASE_SECONDS = 0.24

local function settle_focus(cam: Camera): ()
	if not focus then
		return
	end
	local elapsed = os.clock() - focus.started
	local duration = math.max(0.3, focus.duration)
	local moveWindow = math.max(0.1, duration - RELEASE_SECONDS)
	local move = math.clamp(elapsed / moveWindow, 0, 1)
	local pose = focus_pose(focus.target, move)
	-- The last quarter second leans back to the saved gameplay frame, so the hand-back
	-- to the default camera is a blend, not a cut.
	local out = math.clamp((elapsed - moveWindow) / RELEASE_SECONDS, 0, 1)
	if savedCFrame then
		pose = pose:Lerp(savedCFrame, out * out)
	end
	cam.CFrame = pose
	if elapsed >= duration then
		focus = nil
		restore_camera(cam)
	end
end

local function apply_offset(character: Model?)
	if busy() then
		return
	end
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	local state = shake
	if not state then
		humanoid.CameraOffset = Vector3.zero
		return
	end
	local elapsed = os.clock() - state.started
	if elapsed >= state.duration then
		shake = nil
		humanoid.CameraOffset = Vector3.zero
		return
	end
	local offset = Showcase.shake_offset(elapsed, state.duration, state.amplitude, state.frequency)
	humanoid.CameraOffset = Vector3.new(offset.x, offset.y, offset.z)
end

local function render(delta: number): ()
	local cam = camera()
	if not cam then
		return
	end

	if focus and busy() then
		-- A cutscene took the camera. Give it back at once instead of fighting it.
		focus = nil
		restore_camera(cam)
	elseif focus and cam.CameraType ~= Enum.CameraType.Scriptable then
		-- Another camera owner (a mythical orbit) restored the default type. Drop our
		-- state without writing, so the two owners cannot trade CFrame writes.
		focus = nil
		savedType = nil
		savedCFrame = nil
		savedFov = nil
	end

	local character = player.Character
	apply_offset(character)

	if not focus then
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		local root = character and character:FindFirstChild("HumanoidRootPart")
		local speed = 0
		if humanoid and root and root:IsA("BasePart") then
			local horizontal = Vector3.new(root.AssemblyLinearVelocity.X, 0, root.AssemblyLinearVelocity.Z)
			speed = horizontal.Magnitude
			if humanoid.MoveDirection.Magnitude < 0.05 then
				speed *= 0.25
			end
		end
		local now = os.clock()
		local kick = if now < fovKickUntil then fovKickAmount * math.clamp((fovKickUntil - now) / 0.25, 0, 1) else 0
		local target = if zoomFov then zoomFov else Showcase.fov_for_speed(speed, baseFov) + kick
		local blend = 1 - math.exp(-delta * 5.5)
		currentFov += (target - currentFov) * blend
		if math.abs(currentFov - cam.FieldOfView) > 0.01 and cam.CameraType ~= Enum.CameraType.Scriptable then
			cam.FieldOfView = currentFov
		end
	end

	if focus then
		begin_scriptable(cam)
		settle_focus(cam)
	end
end

function ActionCamera.start(): ()
	if started then
		return
	end
	started = true
	baseFov = if camera() then (camera() :: Camera).FieldOfView else 70
	currentFov = baseFov
	hold_third_person()
	cameraGuard = player:GetPropertyChangedSignal("CameraMode"):Connect(hold_third_person)
	player.CharacterAdded:Connect(function()
		task.wait(0.1)
		hold_third_person()
	end)
	connection = RunService.RenderStepped:Connect(function(delta)
		-- A capture rig needs the camera left exactly where it puts it. The Player
		-- attribute StillCamera hands the camera over, and clears it again.
		if Players.LocalPlayer and Players.LocalPlayer:GetAttribute("StillCamera") == true then
			return
		end
		hold_third_person()
		render(delta)
		fade_crew(delta)
	end)
end

-- A short punch on the lens. `amplitude` is in studs of CameraOffset, the same unit
-- the old hit-feedback path used.
function ActionCamera.shake(amplitude: number, duration: number, frequency: number): ()
	if reduced_motion() then
		amplitude *= 0.25
	end
	local now = os.clock()
	if shake and now - shake.started < shake.duration * 0.5 then
		-- Do not stack two shakes into one jitter.
		return
	end
	shake = {
		amplitude = math.clamp(amplitude, 0, 0.3),
		duration = math.clamp(duration, 0.08, 0.5),
		frequency = math.clamp(frequency, 8, 60),
		started = now,
	}
end

-- A 20-34 ms hold on the lens sells an impact without pausing the server. It yields to
-- a cutscene and restores the previous camera type.
function ActionCamera.hitstop(duration: number): ()
	if reduced_motion() or busy() then
		return
	end
	local cam = camera()
	if not cam or cam.CameraType == Enum.CameraType.Scriptable then
		return
	end
	freezeToken += 1
	local token = freezeToken
	freezeUntil = os.clock() + math.clamp(duration, 0.012, 0.05)
	begin_scriptable(cam)
	task.delay(freezeUntil - os.clock(), function()
		if token ~= freezeToken then
			return
		end
		local live = camera()
		if live and not focus and not busy() then
			restore_camera(live)
		end
	end)
end

-- The prospect scope owns a fixed lens while it is open. Passing nil gives the lens
-- back to the speed curve, so two systems never fight over FieldOfView.
function ActionCamera.zoom(fov: number?): ()
	zoomFov = if fov then math.clamp(fov, 20, 70) else nil
end

function ActionCamera.kick(amount: number, duration: number): ()
	fovKickAmount = math.clamp(amount, 0, 18)
	fovKickUntil = os.clock() + math.clamp(duration, 0.1, 0.6)
end

-- Dramatic framing for a rare find. Returns false when another system owns the camera
-- or the player asked for reduced motion, so the caller can skip the beat cleanly.
function ActionCamera.focus_on(target: Vector3, duration: number): boolean
	if reduced_motion() or busy() then
		return false
	end
	local cam = camera()
	if not cam then
		return false
	end
	if focus then
		focus = nil
		restore_camera(cam)
	end
	if cam.CameraType == Enum.CameraType.Scriptable then
		-- A cutscene or a mythical orbit is in charge.
		return false
	end
	begin_scriptable(cam)
	focus = {
		target = target,
		duration = math.clamp(duration, 0.8, 3),
		started = os.clock(),
	}
	return true
end

function ActionCamera.release(): ()
	local cam = camera()
	focus = nil
	shake = nil
	zoomFov = nil
	fovKickUntil = 0
	if cam then
		restore_camera(cam)
		cam.FieldOfView = baseFov
		currentFov = baseFov
	end
	local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.CameraOffset = Vector3.zero
	end
end

function ActionCamera.stop(): ()
	started = false
	if connection then
		connection:Disconnect()
		connection = nil
	end
	ActionCamera.release()
end

return ActionCamera
