--!strict
-- Client-side presentation for the equipped pickaxe: three mirrored swing arcs, a
-- short trail and spark burst, a target highlight, and a local whoosh so a click
-- always feels like a swing even when no vein is in reach.
--
-- The server owns the hit, the cooldown and the reward. This module only changes
-- local Tool.Grip and local effects; no RemoteEvent is introduced.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))

local SWING_SECONDS = 0.38
local TARGET_RANGE = 13
local GOLD = Color3.fromRGB(255, 214, 110)
local CYAN = Color3.fromRGB(80, 225, 245)

local PickaxeAnimator = {}

local function level_color(level: number): Color3
	return GOLD:Lerp(CYAN, math.clamp((level - 1) / 10, 0, 1))
end

local function make_swing_sound(parent: Instance): Sound
	local cue = SoundAssets.cue("PickaxeSwing")
	local sound = Instance.new("Sound")
	sound.Name = "ClientPickaxeSwing"
	sound.SoundId = cue.id
	sound.Volume = math.min(0.36, cue.volume)
	sound.PlaybackSpeed = cue.speed
	sound.Parent = parent
	return sound
end

local function make_impact_flash(parent: Instance): Frame
	local flash = Instance.new("Frame")
	flash.Name = "PickaxeImpactFlash"
	flash.AnchorPoint = Vector2.new(0.5, 0.5)
	flash.Position = UDim2.fromScale(0.5, 0.5)
	flash.Size = UDim2.fromScale(1, 1)
	flash.BackgroundColor3 = Color3.fromRGB(255, 244, 214)
	flash.BackgroundTransparency = 1
	flash.BorderSizePixel = 0
	flash.ZIndex = 40
	flash.Parent = parent
	return flash
end

local function make_highlight(): Highlight
	local highlight = Instance.new("Highlight")
	highlight.Name = "PickaxeTarget"
	highlight.FillColor = GOLD
	highlight.FillTransparency = 0.82
	highlight.OutlineColor = Color3.fromRGB(255, 240, 196)
	highlight.DepthMode = Enum.HighlightDepthMode.AlwaysOnTop
	highlight.Enabled = false
	highlight.Parent = workspace
	return highlight
end

local function bind_tool(tool: Tool, flash: Frame, sound: Sound, highlight: Highlight): ()
	-- A Tool can arrive in the Backpack before the character's Humanoid exists. Bind
	-- the local effects now and let Activated wait for the equip; refusing to bind here
	-- would leave the Tool permanently marked as watched with no swing connection.
	local base_grip = tool.Grip
	local swing_start = -math.huge
	local swing_variant = 0
	local swing_serial = 0
	local trail: Trail? = nil
	local emitter: ParticleEmitter? = nil
	local glow: PointLight? = nil
	-- The five Blender tiers weld their mesh parts under MeshBody; search the whole Tool
	-- so the trail attaches to the visible head on both purged and fallback builds.
	local head = tool:FindFirstChild("Head", true)
	local handle = tool:FindFirstChild("Handle")
	local connections: { RBXScriptConnection } = {}

	if head and head:IsA("BasePart") and handle and handle:IsA("BasePart") then
		-- The trail runs from the grip to the head, along the swing line. The old pair sat
		-- on the head's Y axis, which is now the 2.08-stud blade length, not the swing.
		local a0 = Instance.new("Attachment")
		a0.Name = "TrailTop"
		a0.Position = Vector3.new(0, 0.5, 0)
		a0.Parent = handle

		local a1 = Instance.new("Attachment")
		a1.Name = "TrailBottom"
		a1.Position = Vector3.new(0, 0, 0)
		a1.Parent = head

		trail = Instance.new("Trail")
		trail.Name = "SwingTrail"
		trail.Attachment0 = a0
		trail.Attachment1 = a1
		trail.Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, GOLD),
			ColorSequenceKeypoint.new(1, CYAN),
		})
		trail.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.25),
			NumberSequenceKeypoint.new(1, 1),
		})
		trail.Lifetime = 0.16
		trail.MinLength = 0.08
		trail.Enabled = false
		trail.Parent = head

		emitter = Instance.new("ParticleEmitter")
		emitter.Name = "SwingSparks"
		emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		emitter.Rate = 0
		emitter.Lifetime = NumberRange.new(0.18, 0.4)
		emitter.Speed = NumberRange.new(2, 5)
		emitter.SpreadAngle = Vector2.new(50, 50)
		emitter.Size = NumberSequence.new(0.12)
		emitter.LightEmission = 1
		emitter.Color = ColorSequence.new(GOLD)
		emitter.Parent = head

		local light = head:FindFirstChild("PickaxeGlow")
		if light and light:IsA("PointLight") then
			glow = light
		end
	end

	local function apply_level(): ()
		local raw = tool:GetAttribute("PickaxeLevel")
		local level = if typeof(raw) == "number" then math.max(1, raw) else 1
		local color = level_color(level)
		if glow then
			glow.Color = color
			glow.Brightness = 0.18 + level * 0.035
			glow.Range = 4 + level * 0.35
		end
		if emitter then
			emitter.Color = ColorSequence.new(color)
		end
		if trail then
			trail.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, color), ColorSequenceKeypoint.new(1, CYAN) })
		end
	end
	apply_level()
	table.insert(connections, tool:GetAttributeChangedSignal("PickaxeLevel"):Connect(apply_level))

	table.insert(
		connections,
		tool.Activated:Connect(function()
			swing_serial += 1
			local serial = swing_serial
			swing_start = os.clock()
			swing_variant = swing_variant % 3 + 1
			sound:Play()
			if emitter then
				emitter:Emit(7)
			end
			local impact_at = 0.19
			task.delay(impact_at, function()
				-- Drop the flash from an older swing instead of letting it land late.
				if serial == swing_serial then
					flash.BackgroundTransparency = 0.94
					TweenService:Create(
						flash,
						TweenInfo.new(0.16, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
						{ BackgroundTransparency = 1 }
					):Play()
				end
			end)
		end)
	)

	table.insert(
		connections,
		RunService.RenderStepped:Connect(function()
			if tool.Parent == nil then
				return
			end
			local elapsed = os.clock() - swing_start
			local phase = elapsed / SWING_SECONDS
			if phase >= 0 and phase < 1 then
				local pose = Mining.swing_pose(phase, swing_variant)
				tool.Grip = base_grip
					* CFrame.Angles(pose.pitch, pose.yaw, pose.roll)
					* CFrame.new(0, pose.lift, 0)
				if trail then
					trail.Enabled = phase > 0.12 and phase < 0.86
				end
			else
				if trail then
					trail.Enabled = false
				end
				local sway = math.sin(os.clock() * 2.1) * 0.018
				tool.Grip = base_grip * CFrame.Angles(sway, sway * 0.5, 0)
			end
		end)
	)

	table.insert(
		connections,
		tool.Destroying:Connect(function()
			for _, connection in connections do
				connection:Disconnect()
			end
			if highlight.Adornee == tool then
				highlight.Enabled = false
			end
		end)
	)
end

function PickaxeAnimator.start(player: Player): ()
	local playerGui = player:WaitForChild("PlayerGui")
	local gui = Instance.new("ScreenGui")
	gui.Name = "PickaxeSwingHUD"
	gui.ResetOnSpawn = false
	gui.IgnoreGuiInset = true
	gui.DisplayOrder = 45
	gui.Parent = playerGui

	local flash = make_impact_flash(gui)
	local sound = make_swing_sound(SoundService)
	local highlight = make_highlight()
	local bound: { [Tool]: boolean } = {}

	local function add_tool(instance: Instance): ()
		if not instance:IsA("Tool") or instance.Name ~= "Pickaxe" or bound[instance] then
			return
		end
		bound[instance] = true
		bind_tool(instance, flash, sound, highlight)
	end

	local function watch_character(character: Model): ()
		for _, child in character:GetChildren() do
			add_tool(child)
		end
		character.ChildAdded:Connect(add_tool)
	end

	local function watch_backpack(backpack: Instance): ()
		for _, child in backpack:GetChildren() do
			add_tool(child)
		end
		backpack.ChildAdded:Connect(add_tool)
	end

	player.CharacterAdded:Connect(watch_character)
	player.ChildAdded:Connect(function(child)
		if child:IsA("Backpack") then
			watch_backpack(child)
		end
	end)
	if player.Character then
		watch_character(player.Character)
	end
	local backpack = player:FindFirstChildOfClass("Backpack")
	if backpack then
		watch_backpack(backpack)
	end

	-- The nearest active vein gets a local outline, so the click target is obvious
	-- without a ProximityPrompt or a per-frame server message.
	task.spawn(function()
		while player.Parent do
			local world = workspace:FindFirstChild("HiddenGemsWorld")
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			local nearest: BasePart? = nil
			local best = TARGET_RANGE
			if world and root and root:IsA("BasePart") then
				-- Veins live directly under the quarry, under VerdantWilds, and under each
				-- expedition folder. Scan recursively so every territory highlights.
				for _, model in world:GetDescendants() do
					if model:IsA("Model") and model.Name == "CrystalVein" then
						local core = model:FindFirstChild("Core")
						if core and core:IsA("BasePart") and core:GetAttribute("VeinActive") == true then
							local distance = (core.Position - root.Position).Magnitude
							if distance <= best then
								nearest = core
								best = distance
							end
						end
					end
				end
			end
			highlight.Adornee = nearest
			highlight.Enabled = nearest ~= nil
			task.wait(0.12)
		end
	end)
end

return PickaxeAnimator
