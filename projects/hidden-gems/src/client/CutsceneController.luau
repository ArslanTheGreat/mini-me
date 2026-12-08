--!strict
-- Server-signaled cutscenes. The server packs "sceneId|serial" into one player
-- attribute, so the client never guesses which expedition moment it is watching.
-- Camera, FOV, letterbox and skip are local; the result of the trip stays server-owned.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Configs = require(Shared:WaitForChild("Configs"))
local Cutscenes = require(Shared:WaitForChild("Cutscenes"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local EASING: { [string]: Enum.EasingStyle } = {
	Linear = Enum.EasingStyle.Linear,
	Sine = Enum.EasingStyle.Sine,
	Quad = Enum.EasingStyle.Quad,
	Cubic = Enum.EasingStyle.Cubic,
	Quart = Enum.EasingStyle.Quart,
}

local CutsceneController = {}

local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsCinematic"
gui.ResetOnSpawn = false
gui.DisplayOrder = 40
gui.Enabled = false
gui.Parent = playerGui

local topBar = Instance.new("Frame")
topBar.AnchorPoint = Vector2.new(0, 0)
topBar.Position = UDim2.fromScale(0, 0)
topBar.Size = UDim2.fromScale(1, 0.11)
topBar.BackgroundColor3 = Color3.fromRGB(3, 5, 9)
topBar.BackgroundTransparency = 0.05
topBar.BorderSizePixel = 0
topBar.Parent = gui
local bottomBar = topBar:Clone()
bottomBar.AnchorPoint = Vector2.new(0, 1)
bottomBar.Position = UDim2.fromScale(0, 1)
bottomBar.Size = UDim2.fromScale(1, 0.16)
bottomBar.Parent = gui

local title = Instance.new("TextLabel")
title.AnchorPoint = Vector2.new(0, 0.5)
title.Position = UDim2.fromScale(0, 0.65)
title.Size = UDim2.fromScale(1, 0.3)
title.BackgroundTransparency = 1
title.Font = Enum.Font.GothamBlack
title.Text = ""
title.TextColor3 = Color3.fromRGB(255, 220, 150)
title.TextSize = 24
title.TextTransparency = 0.1
title.Parent = topBar

local caption = Instance.new("TextLabel")
caption.AnchorPoint = Vector2.new(0, 0.5)
caption.Position = UDim2.fromScale(0, 0.95)
caption.Size = UDim2.fromScale(1, 0.25)
caption.BackgroundTransparency = 1
caption.Font = Enum.Font.GothamMedium
caption.Text = "SPACE / E TO SKIP"
caption.TextColor3 = Color3.fromRGB(235, 242, 250)
caption.TextSize = 10
caption.TextTransparency = 0.42
caption.Parent = bottomBar

local playing = false
local skipped = false
local activeToken = 0
local activeTween: Tween? = nil
local lastSerial = ""
local originalCameraType: Enum.CameraType? = nil
local originalCFrame: CFrame? = nil
local originalFov = 70
local canSkip = false
local activeSceneId = ""
local seenScenes: { [string]: boolean } = {}
local hiddenGuis: { [ScreenGui]: boolean } = {}
local restoreWalk = 16
local restoreJump = 50
local restoreJumpHeight = 7.2
local restoreUseJumpPower = true
local shakeConnection: RBXScriptConnection? = nil

local function set_camera_scriptable(): Camera?
	local camera = workspace.CurrentCamera
	if not camera then
		return nil
	end
	if originalCameraType == nil then
		-- A very short hit-stop holds the lens as Scriptable. Treat that as a transient
		-- effect, not as the player's camera mode, so the cutscene never restores a frozen
		-- Scriptable camera when it ends.
		originalCameraType = if camera.CameraType == Enum.CameraType.Scriptable then Enum.CameraType.Custom else camera.CameraType
		originalCFrame = camera.CFrame
		originalFov = camera.FieldOfView
	end
	camera.CameraType = Enum.CameraType.Scriptable
	return camera
end

local rayParams = RaycastParams.new()
rayParams.FilterType = Enum.RaycastFilterType.Exclude
rayParams.IgnoreWater = true

-- Place the camera on the near side of the first world hit between its look target and
-- the authored position. The authored shot still owns the composition; this only stops
-- a cave wall from swallowing the lens.
local function safe_position(position: Vector3, look: Vector3): Vector3
	local character = player.Character
	local exclude: { Instance } = {}
	if character then
		table.insert(exclude, character)
	end
	rayParams.FilterDescendantsInstances = exclude
	local direction = position - look
	local result = workspace:Raycast(look, direction, rayParams)
	if result then
		local distance = math.max(1.2, (result.Position - look).Magnitude - 0.8)
		if direction.Magnitude > 0.01 then
			return look + direction.Unit * distance
		end
	end
	return position
end

-- The cinematic owns the whole screen. Hide every other ScreenGui (HUD, deck, depth
-- meter, swing flash) and remember its prior state instead of only hiding the main HUD:
-- a swing flash at DisplayOrder 45 otherwise draws over the letterbox at 40.
local function hide_guis(): ()
	hiddenGuis = {}
	for _, child in playerGui:GetChildren() do
		if child:IsA("ScreenGui") and child.Name ~= "HiddenGemsCinematic" then
			hiddenGuis[child] = child.Enabled
			child.Enabled = false
		end
	end
end

local function restore_guis(): ()
	for screenGui, wasEnabled in hiddenGuis do
		if screenGui.Parent then
			screenGui.Enabled = wasEnabled
		end
	end
	hiddenGuis = {}
end

local function restore_controls()
	local camera = workspace.CurrentCamera
	if camera and originalCameraType and originalCFrame and camera.CameraType == Enum.CameraType.Scriptable then
		local savedType = originalCameraType
		local savedFrame = originalCFrame
		local savedFov = originalFov
		-- The PDF asks for a 0.6 s eased return rather than a hard snap. The player's
		-- controls and HUD restore immediately; only the lens eases home.
		local tween = TweenService:Create(
			camera,
			TweenInfo.new(Configs.cutsceneReturnSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
			{ CFrame = savedFrame, FieldOfView = savedFov }
		)
		tween:Play()
		task.delay(Configs.cutsceneReturnSeconds, function()
			if not playing and camera.Parent then
				camera.CameraType = savedType
				camera.FieldOfView = savedFov
			end
		end)
	elseif camera then
		camera.CameraType = originalCameraType or Enum.CameraType.Custom
		camera.FieldOfView = originalFov
	end
	originalCameraType = nil
	originalCFrame = nil
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.WalkSpeed = restoreWalk
		humanoid.JumpPower = restoreJump
		humanoid.JumpHeight = restoreJumpHeight
		humanoid.UseJumpPower = restoreUseJumpPower
	end
	gui.Enabled = false
	restore_guis()
end

local function stop_shake()
	if shakeConnection then
		shakeConnection:Disconnect()
		shakeConnection = nil
	end
end

local function start_shot(camera: Camera, shot: Cutscenes.Shot, offset: Vector3)
	local style = EASING[shot.easing] or Enum.EasingStyle.Quad
	local info = TweenInfo.new(shot.duration, style, Enum.EasingDirection.InOut)
	if activeTween then
		activeTween:Cancel()
		activeTween = nil
	end
	local finishLook = Vector3.new(shot.lookEnd.x, shot.lookEnd.y, shot.lookEnd.z) + offset
	local finishPosition = safe_position(Vector3.new(shot.finish.x, shot.finish.y, shot.finish.z) + offset, finishLook)
	local tween = TweenService:Create(camera, info, {
		CFrame = CFrame.lookAt(finishPosition, finishLook),
		FieldOfView = shot.endFov,
	})
	local amplitude = math.max(0, shot.shake) * 0.055
	shakeConnection = RunService.RenderStepped:Connect(function()
		if not playing or not camera.Parent then
			return
		end
		local phase = os.clock() * (22 + shot.shake * 9)
		local x = math.sin(phase * 1.7) * amplitude
		local y = math.cos(phase * 2.3) * amplitude * 0.75
		local z = math.sin(phase * 3.1) * amplitude * 0.5
		camera.CFrame = camera.CFrame * CFrame.Angles(x * 0.03, y * 0.03, z * 0.02)
	end)
	activeTween = tween
	tween:Play()
	tween.Completed:Wait()
	if activeTween == tween then
		activeTween = nil
	end
	stop_shake()
end

local function play(sceneId: string, focus: Vector3?)
	local scene = Cutscenes.by_id(sceneId)
	if not scene then
		return
	end
	activeToken += 1
	local token = activeToken
	if activeTween then
		activeTween:Cancel()
		activeTween = nil
	end
	playing = false
	skipped = false
	activeSceneId = sceneId
	canSkip = seenScenes[sceneId] == true
	gui.Enabled = true
	title.Text = scene.title
	title.TextTransparency = 0.1
	caption.Text = if canSkip then "SPACE / E TO SKIP" else "CINEMATIC · FIRST VIEWING"
	caption.TextTransparency = 0.42
	hide_guis()
	local camera = set_camera_scriptable()
	playing = true
	player:SetAttribute("CutsceneActive", true)
	if not camera then
		playing = false
		player:SetAttribute("CutsceneActive", false)
		gui.Enabled = false
		restore_guis()
		return
	end
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		restoreWalk = humanoid.WalkSpeed
		restoreJump = humanoid.JumpPower
		restoreJumpHeight = humanoid.JumpHeight
		restoreUseJumpPower = humanoid.UseJumpPower
		humanoid.WalkSpeed = 0
		humanoid.JumpPower = 0
		humanoid.JumpHeight = 0
	end
	local offset = if sceneId == "LegendaryFind" and focus then focus + Vector3.new(0, 1.4, 0) else Vector3.zero
	task.spawn(function()
		for index, shot in scene.shots do
			if not playing or token ~= activeToken or skipped then
				break
			end
			local startLook = Vector3.new(shot.lookStart.x, shot.lookStart.y, shot.lookStart.z) + offset
			local startPosition = safe_position(Vector3.new(shot.start.x, shot.start.y, shot.start.z) + offset, startLook)
			camera.CFrame = CFrame.lookAt(startPosition, startLook)
			camera.FieldOfView = shot.startFov
			start_shot(camera, shot, offset)
			if index < #scene.shots and not skipped then
				task.wait(0.08)
			end
		end
		if token == activeToken then
			playing = false
			seenScenes[sceneId] = true
			player:SetAttribute("CutsceneActive", false)
			stop_shake()
			restore_controls()
		end
	end)
end

local function skip()
	if not playing or not canSkip then
		return
	end
	skipped = true
	playing = false
	activeToken += 1
	seenScenes[activeSceneId] = true
	if activeTween then
		activeTween:Cancel()
		activeTween = nil
	end
	player:SetAttribute("CutsceneActive", false)
	stop_shake()
	restore_controls()
end

local function parse_event(value: string): (string?, string?, Vector3?)
	local sceneId, serial, x, y, z = string.match(value, "^([^|]+)|([^|]+)|([^|]+)|([^|]+)|([^|]+)$")
	if sceneId and serial then
		local fx, fy, fz = tonumber(x), tonumber(y), tonumber(z)
		if fx and fy and fz then
			return sceneId, serial, Vector3.new(fx, fy, fz)
		end
		return sceneId, serial, nil
	end
	-- Backward compatibility with the old scene|serial attribute during a hot reload.
	sceneId, serial = string.match(value, "^([^|]+)|(.+)$")
	return sceneId, serial, nil
end

player:GetAttributeChangedSignal("CutsceneEvent"):Connect(function()
	local sceneId, serial, focus = parse_event(tostring(player:GetAttribute("CutsceneEvent") or ""))
	if not sceneId or not serial or serial == lastSerial then
		return
	end
	lastSerial = serial
	play(sceneId, focus)
end)

UserInputService.InputBegan:Connect(function(input: InputObject, processed: boolean)
	if processed then
		return
	end
	if playing and (input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.E) then
		skip()
	end
end)

function CutsceneController.skip()
	skip()
end

function CutsceneController.is_playing(): boolean
	return playing
end

function CutsceneController.start()
	-- The server may have sent a cutscene before this module finished loading.
	local sceneId, serial, focus = parse_event(tostring(player:GetAttribute("CutsceneEvent") or ""))
	if sceneId and serial and serial ~= lastSerial then
		lastSerial = serial
		play(sceneId, focus)
	end
end

return CutsceneController
