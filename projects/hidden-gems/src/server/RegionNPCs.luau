--!strict
-- Original v58 regional NPCs. They are server-built, anchored models with a proximity
-- prompt, a shuffled line pool, a subtitle bubble and a short voice-styled cue. The cue
-- is a Roblox-provided comms ping, not synthesised speech; no claim of TTS is made.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Abyss = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Abyss"))

type NpcRig = {
	neck: Motor6D,
	hipL: Motor6D,
	hipR: Motor6D,
}

type NpcState = {
	model: Model,
	root: BasePart,
	rig: NpcRig,
	bubble: BillboardGui,
	text: TextLabel,
	sound: Sound,
	lines: { string },
	nextLine: number,
	lastLine: string?,
	home: Vector3,
	wander: number,
	phase: number,
	serial: number,
}

local RegionNPCs = {}
local states: { NpcState } = {}

local function part(parent: Instance, name: string, size: Vector3, color: Color3, material: Enum.Material, cframe: CFrame): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.CFrame = cframe
	item.Color = color
	item.Material = material
	item.Anchored = false
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.Massless = true
	item.Parent = parent
	return item
end

local function weld(parent: Instance, root: BasePart, item: BasePart): ()
	local joint = Instance.new("WeldConstraint")
	joint.Part0 = root
	joint.Part1 = item
	joint.Parent = parent
end

local function motor(name: string, root: BasePart, item: BasePart, c0: CFrame, c1: CFrame): Motor6D
	local joint = Instance.new("Motor6D")
	joint.Name = name
	joint.Part0 = root
	joint.Part1 = item
	joint.C0 = c0
	joint.C1 = c1
	joint.Parent = root
	return joint
end

local function outfit(npc: Abyss.Npc): { torso: Color3, accent: Color3, helmet: Color3, gear: string }
	if npc.region == "forge" then
		return {
			torso = Color3.fromRGB(54, 40, 34),
			accent = Color3.fromRGB(255, 132, 72),
			helmet = Color3.fromRGB(26, 24, 28),
			gear = "hammer",
		}
	elseif npc.region == "volcano" then
		return {
			torso = Color3.fromRGB(44, 40, 38),
			accent = Color3.fromRGB(255, 174, 92),
			helmet = Color3.fromRGB(28, 26, 26),
			gear = "staff",
		}
	elseif npc.region == "trench" or npc.region == "ruins" then
		return {
			torso = Color3.fromRGB(34, 42, 58),
			accent = Color3.fromRGB(112, 144, 255),
			helmet = Color3.fromRGB(52, 72, 88),
			gear = "dive",
		}
	elseif npc.region == "dome" or npc.region == "research" then
		return {
			torso = Color3.fromRGB(198, 212, 220),
			accent = Color3.fromRGB(116, 238, 224),
			helmet = Color3.fromRGB(86, 150, 160),
			gear = "console",
		}
	elseif npc.region == "kelp" then
		return {
			torso = Color3.fromRGB(36, 82, 66),
			accent = Color3.fromRGB(154, 224, 160),
			helmet = Color3.fromRGB(48, 70, 54),
			gear = "pole",
		}
	end
	return {
		torso = Color3.fromRGB(210, 126, 52),
		accent = Color3.fromRGB(255, 214, 130),
		helmet = Color3.fromRGB(214, 178, 120),
		gear = "sonar",
	}
end

local function build_model(npc: Abyss.Npc): (Model, BasePart, NpcRig, BillboardGui, TextLabel, Sound)
	local look = outfit(npc)
	local model = Instance.new("Model")
	model.Name = "RegionNPC_" .. npc.id
	local root = part(model, "Root", Vector3.new(2.4, 4.4, 1.4), look.torso, Enum.Material.SmoothPlastic, CFrame.new(npc.at.x, npc.at.y + 2.4, npc.at.z))
	root.Anchored = true
	root.CanCollide = true
	model.PrimaryPart = root
	local head = part(model, "Head", Vector3.new(2.0, 2.0, 2.0), Color3.fromRGB(222, 188, 154), Enum.Material.SmoothPlastic, root.CFrame * CFrame.new(0, 2.9, 0))
	local helmet = part(model, "Helmet", Vector3.new(2.25, 1.1, 2.2), look.helmet, Enum.Material.Metal, root.CFrame * CFrame.new(0, 3.65, 0))
	local armL = part(model, "ArmL", Vector3.new(0.7, 3.2, 0.7), look.torso, Enum.Material.SmoothPlastic, root.CFrame * CFrame.new(-1.65, 0.2, 0))
	local armR = part(model, "ArmR", Vector3.new(0.7, 3.2, 0.7), look.torso, Enum.Material.SmoothPlastic, root.CFrame * CFrame.new(1.65, 0.2, 0))
	local legL = part(model, "LegL", Vector3.new(0.8, 3.0, 0.8), look.accent, Enum.Material.SmoothPlastic, root.CFrame * CFrame.new(-0.7, -3.2, 0))
	local legR = part(model, "LegR", Vector3.new(0.8, 3.0, 0.8), look.accent, Enum.Material.SmoothPlastic, root.CFrame * CFrame.new(0.7, -3.2, 0))
	local neck = motor("Neck", root, head, CFrame.new(0, 2.9, 0), CFrame.new())
	-- The helmet follows the head, so a look-at turn does not leave the helmet behind.
	weld(model, head, helmet)
	weld(model, root, armL)
	weld(model, root, armR)
	local hipL = motor("HipL", root, legL, CFrame.new(-0.7, -1.7, 0), CFrame.new(0, 1.5, 0))
	local hipR = motor("HipR", root, legR, CFrame.new(0.7, -1.7, 0), CFrame.new(0, 1.5, 0))
	local rig: NpcRig = { neck = neck, hipL = hipL, hipR = hipR }

	-- A small role prop keeps each archetype distinct at distance.
	local prop = part(model, "Prop", Vector3.new(0.4, 3.4, 0.4), look.accent, Enum.Material.Metal, root.CFrame * CFrame.new(1.9, -0.5, 0.3))
	prop.CFrame *= CFrame.Angles(0, 0, math.rad(14))
	weld(model, root, prop)
	if look.gear == "console" then
		local screen = part(model, "Console", Vector3.new(2.2, 1.2, 0.5), look.accent, Enum.Material.Neon, root.CFrame * CFrame.new(0, 1.0, 1.15))
		weld(model, root, screen)
	elseif look.gear == "staff" then
		local tip = part(model, "StaffTip", Vector3.new(0.9, 0.9, 0.9), Color3.fromRGB(255, 130, 70), Enum.Material.Neon, prop.CFrame * CFrame.new(0, 1.8, 0))
		tip.Shape = Enum.PartType.Ball
		weld(model, root, tip)
	end
	local glow = part(model, "RoleLight", Vector3.new(0.5, 0.5, 0.5), look.accent, Enum.Material.Neon, root.CFrame * CFrame.new(0, 1.9, 0.9))
	glow.Transparency = 0.5
	weld(model, root, glow)
	local point = Instance.new("PointLight")
	point.Color = look.accent
	point.Range = 12
	point.Brightness = 0.8
	point.Parent = glow

	local bubble = Instance.new("BillboardGui")
	bubble.Name = "SpeechBubble"
	bubble.Size = UDim2.fromOffset(280, 68)
	bubble.StudsOffset = Vector3.new(0, 5.8, 0)
	bubble.AlwaysOnTop = true
	bubble.MaxDistance = 55
	bubble.Enabled = false
	bubble.Parent = head
	local text = Instance.new("TextLabel")
	text.BackgroundTransparency = 1
	text.Size = UDim2.fromScale(1, 1)
	text.Font = Enum.Font.Gotham
	text.TextColor3 = Color3.fromRGB(238, 246, 250)
	text.TextSize = 12
	text.TextStrokeTransparency = 0.45
	text.TextWrapped = true
	text.Parent = bubble

	local plate = Instance.new("BillboardGui")
	plate.Size = UDim2.fromOffset(190, 34)
	plate.StudsOffset = Vector3.new(0, 6.8, 0)
	plate.AlwaysOnTop = true
	plate.MaxDistance = 60
	plate.Parent = head
	local name = Instance.new("TextLabel")
	name.BackgroundTransparency = 1
	name.Size = UDim2.fromScale(1, 0.62)
	name.Font = Enum.Font.GothamBold
	name.Text = string.upper(npc.name)
	name.TextColor3 = look.accent
	name.TextSize = 11
	name.TextStrokeTransparency = 0.4
	name.Parent = plate
	local role = Instance.new("TextLabel")
	role.BackgroundTransparency = 1
	role.Position = UDim2.fromScale(0, 0.62)
	role.Size = UDim2.fromScale(1, 0.38)
	role.Font = Enum.Font.Gotham
	role.Text = string.upper(npc.role)
	role.TextColor3 = Color3.fromRGB(178, 194, 206)
	role.TextSize = 8
	role.Parent = plate

	local sound = Instance.new("Sound")
	sound.Name = "VoiceCue"
	sound.SoundId = "rbxasset://sounds/electronicpingshort.wav"
	sound.Volume = 0.22
	sound.RollOffMaxDistance = 35
	sound.RollOffMode = Enum.RollOffMode.InverseTapered
	sound.Parent = head

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "TalkPrompt"
	prompt.ActionText = "Talk"
	prompt.ObjectText = npc.name
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 16
	prompt.RequiresLineOfSight = false
	prompt.KeyboardKeyCode = Enum.KeyCode.E
	prompt.Parent = head
	return model, root, rig, bubble, text, sound
end

local function speak(state: NpcState, player: Player?): ()
	local choices = state.lines
	if #choices == 0 then
		return
	end
	local line = choices[math.random(1, #choices)]
	if line == state.lastLine and #choices > 1 then
		line = choices[(math.random(1, #choices - 1))]
	end
	-- Cross-system reaction: an NPC notices the summoned gem girl. The server owns
	-- MuseActive, so a tampered client cannot make the line appear.
	if player and player:GetAttribute("MuseActive") == true then
		line = "That gem girl follows you. The Muses do not choose the timid."
	end
	state.lastLine = line
	state.serial += 1
	local serial = state.serial
	state.text.Text = line
	state.bubble.Enabled = true
	state.sound.PlaybackSpeed = 0.86 + math.random() * 0.24
	state.sound:Play()
	task.delay(5.5, function()
		if state.bubble.Parent and state.serial == serial then
			state.bubble.Enabled = false
		end
	end)
end

function RegionNPCs.build(parent: Instance): { count: number, folder: Folder }
	local folder = Instance.new("Folder")
	folder.Name = "RegionNPCs"
	folder.Parent = parent
	table.clear(states)
	for _, npc in Abyss.npcs() do
		local model, root, rig, bubble, text, sound = build_model(npc)
		model.Parent = folder
		root:SetAttribute("NpcId", npc.id)
		root:SetAttribute("Region", npc.region)
		root:SetAttribute("VoiceLineCount", #npc.lines)
		table.insert(states, {
			model = model,
			root = root,
			rig = rig,
			bubble = bubble,
			text = text,
			sound = sound,
			lines = npc.lines,
			nextLine = os.clock() + math.random(6, 14),
			lastLine = nil,
			home = root.Position,
			wander = npc.wander,
			phase = math.random() * math.pi * 2,
			serial = 0,
		})
		local npcState = states[#states]
		local prompt = root:FindFirstChild("TalkPrompt", true)
		if prompt and prompt:IsA("ProximityPrompt") then
			prompt.Triggered:Connect(function(player: Player)
				local character = player.Character
				local characterRoot = character and character:FindFirstChild("HumanoidRootPart")
				if not characterRoot or not characterRoot:IsA("BasePart") then
					return
				end
				if (characterRoot.Position - root.Position).Magnitude > 19 then
					return
				end
				speak(npcState, player)
				player:SetAttribute("NpcLine", string.format("%d|%s|%s", npcState.serial, npc.name, npcState.lastLine or ""))
			end)
		end
	end
	folder:SetAttribute("NpcCount", #states)
	return { count = #states, folder = folder }
end

-- Ambient lines and a small anchored patrol. This is only started by Boot in a running
-- server; a headless inspection gets the static NPC roster without a recurring loop.
function RegionNPCs.start(): ()
	if not RunService:IsRunning() then
		return
	end
	task.spawn(function()
		while true do
			task.wait(1.8)
			local now = os.clock()
			for _, state in states do
				if not state.model.Parent then
					continue
				end
				local phase = state.phase + now * 0.05
				if state.wander > 0 then
					state.root.CFrame = CFrame.new(
						state.home.X + math.sin(phase) * state.wander,
						state.home.Y,
						state.home.Z + math.cos(phase * 0.8) * state.wander * 0.4
					)
				end
				-- Head look-at and a small leg swing. The rig uses Motor6D joints, so the
				-- animation is real server-side joint motion, not a rigid block turn.
				local nearest: Player? = nil
				local lookAt: Vector3? = nil
				local best = 34
				for _, player in game:GetService("Players"):GetPlayers() do
					local character = player.Character
					local root = character and character:FindFirstChild("HumanoidRootPart")
					if root and root:IsA("BasePart") then
						local gap = (root.Position - state.root.Position).Magnitude
						if gap <= best then
							best = gap
							nearest = player
							lookAt = root.Position
						end
					end
				end
				if lookAt then
					local direction = state.root.CFrame:VectorToObjectSpace(lookAt - state.root.Position)
					local yaw = math.clamp(math.atan2(-direction.X, -direction.Z), -1.0, 1.0)
					local pitch = math.clamp(math.asin(math.clamp(direction.Unit.Y, -1, 1)), -0.35, 0.35)
					state.rig.neck.Transform = state.rig.neck.Transform:Lerp(CFrame.Angles(pitch, yaw, 0), 0.2)
				else
					state.rig.neck.Transform = state.rig.neck.Transform:Lerp(CFrame.new(), 0.08)
				end
				local swing = math.sin(now * 2.2 + state.phase) * 0.22
				state.rig.hipL.Transform = CFrame.Angles(swing, 0, 0)
				state.rig.hipR.Transform = CFrame.Angles(-swing, 0, 0)
				if now >= state.nextLine then
					if nearest then
						speak(state)
					end
					state.nextLine = now + math.random(14, 26)
				end
			end
		end
	end)
end

return RegionNPCs
