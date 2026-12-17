--!nonstrict
-- ServerScriptService/BetaServer/TownDresser
-- Pass 57: the nine Wellmouth folk stop looking like default characters.
-- Work clothes in the palette, one warm accent each, a prop in the hand, an idle sway and a work
-- loop, and a turn to face the player who comes close.

local RunService = game:GetService("RunService")
local Players = game:GetService("Players")

local Dresser = {}

local P = {
	skinWarm = Color3.fromRGB(150, 116, 92),
	skinDeep = Color3.fromRGB(112, 82, 64),
	skinLight = Color3.fromRGB(178, 142, 112),
	timberDark = Color3.fromRGB(96, 70, 48),
	timberMid = Color3.fromRGB(126, 94, 64),
	plaster = Color3.fromRGB(150, 140, 122),
	stoneGrey = Color3.fromRGB(132, 130, 124),
	stoneWarm = Color3.fromRGB(130, 116, 96),
	rust = Color3.fromRGB(124, 84, 58),
	brass = Color3.fromRGB(150, 118, 68),
	copper = Color3.fromRGB(160, 104, 66),
	moss = Color3.fromRGB(96, 124, 78),
	flame = Color3.fromRGB(195, 146, 82),
	shadow = Color3.fromRGB(38, 34, 40),
}

-- name = { skin, cloth, accent, prop, motion }
-- keyed by the model name the folk builder uses, so the match is exact
local DRESS = {
	{ "Person_shopkeeper", "Marlow", P.skinWarm, P.timberDark, P.brass, "ledger", "wipe" },
	{ "Person_queue_one", "Ida", P.skinLight, P.timberMid, P.copper, "basket", "sort" },
	{ "Person_queue_two", "Nell", P.skinDeep, P.stoneWarm, P.flame, "fish", "mend" },
	{ "Person_well_keeper", "Sedge", P.skinWarm, P.timberDark, P.brass, "lantern", "swing" },
	{ "Person_smith", "Bram", P.skinDeep, P.shadow, P.rust, "hammer", "hammer" },
	{ "Person_walker_one", "Toby", P.skinWarm, P.timberMid, P.stoneWarm, "rope", "coil" },
	{ "Person_walker_two", "Rowe", P.skinLight, P.stoneGrey, P.brass, "keys", "jangle" },
	{ "Person_sweeper", "Pip", P.skinWarm, P.timberDark, P.moss, "broom", "sweep" },
	{ "Person_sitter", "Ottilie", P.skinDeep, P.plaster, P.copper, "pot", "stir" },
}

local props = {} -- { weld, base, kind, phase }

local function weldPart(hand, name, size, offset, colour, material)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = colour
	p.Material = material
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Massless = true
	p.CFrame = hand.CFrame * offset
	p.Parent = hand.Parent
	local weld = Instance.new("Weld")
	weld.Name = name .. " weld"
	weld.Part0 = hand
	weld.Part1 = p
	weld.C0 = offset
	weld.C1 = CFrame.new()
	weld.Parent = p
	return p, weld
end

local function buildProp(model, kind, accent, dark)
	local hand = model:FindFirstChild("RightHand") or model:FindFirstChild("Right Arm")
	if not hand or not hand:IsA("BasePart") then
		return nil
	end
	local offset = CFrame.new(0, -0.6, -0.3)
	local part, weld
	local extra = nil
	if kind == "ledger" then
		part, weld = weldPart(hand, "Ledger", Vector3.new(0.9, 0.12, 0.65), offset * CFrame.new(0, 0, -0.4), dark, Enum.Material.Fabric)
	elseif kind == "basket" then
		part, weld = weldPart(hand, "Basket", Vector3.new(1.2, 0.7, 1.0), offset * CFrame.new(0, -0.2, -0.5), P.stoneWarm, Enum.Material.WoodPlanks)
	elseif kind == "fish" then
		part, weld = weldPart(hand, "Fish", Vector3.new(1.3, 0.28, 0.42), offset * CFrame.new(0, -0.1, -0.6), P.stoneGrey, Enum.Material.SmoothPlastic)
	elseif kind == "lantern" then
		part, weld = weldPart(hand, "Lantern", Vector3.new(0.55, 0.75, 0.55), offset * CFrame.new(0, -0.4, -0.7), P.flame, Enum.Material.Glass)
		local light = Instance.new("PointLight")
		light.Color = P.flame
		light.Brightness = 1.0
		light.Range = 12
		light.Shadows = false
		light.Parent = part
	elseif kind == "hammer" then
		part, weld = weldPart(hand, "Hammer", Vector3.new(0.22, 1.5, 0.22), offset * CFrame.new(0, -0.3, -0.7), P.timberMid, Enum.Material.WoodPlanks)
		local _, headWeld = weldPart(hand, "Hammer head", Vector3.new(0.8, 0.4, 0.4), offset * CFrame.new(0, -1.05, -0.7), P.rust, Enum.Material.CorrodedMetal)
		extra = headWeld
	elseif kind == "rope" then
		part, weld = weldPart(hand, "Rope", Vector3.new(0.6, 0.6, 0.6), offset * CFrame.new(0, -0.3, -0.6), P.stoneWarm, Enum.Material.Fabric)
	elseif kind == "keys" then
		part, weld = weldPart(hand, "Key ring", Vector3.new(0.5, 0.5, 0.1), offset * CFrame.new(0, -0.4, -0.6), P.brass, Enum.Material.Metal)
	elseif kind == "broom" then
		part, weld = weldPart(hand, "Broom", Vector3.new(0.18, 2.2, 0.18), offset * CFrame.new(0, -0.5, -0.8), P.timberMid, Enum.Material.WoodPlanks)
		local _, headWeld = weldPart(hand, "Broom head", Vector3.new(1.0, 0.5, 0.3), offset * CFrame.new(0, -1.55, -0.8), P.moss, Enum.Material.LeafyGrass)
		extra = headWeld
	elseif kind == "pot" then
		part, weld = weldPart(hand, "Pot", Vector3.new(0.9, 0.8, 0.9), offset * CFrame.new(0, -0.3, -0.7), P.copper, Enum.Material.Metal)
	end
	if part and weld then
		local phase = math.random() * 6.28
		table.insert(props, { weld = weld, base = weld.C0, kind = kind, phase = phase, accent = accent })
		-- Pass 20 round 10: every part of a two-part tool swings together, not only the shaft.
		if extra then
			table.insert(props, { weld = extra, base = extra.C0, kind = kind, phase = phase, accent = accent })
		end
	end
	return part
end

-- The work loop: one small motion per trade, driven on one Heartbeat.
local MOTION = {
	hammer = { axis = "X", amplitude = 0.75, speed = 2.4 },
	mend = { axis = "Z", amplitude = 0.5, speed = 1.8 },
	wipe = { axis = "Z", amplitude = 0.55, speed = 1.4 },
	stir = { axis = "Y", amplitude = 0.9, speed = 1.2 },
	sweep = { axis = "Z", amplitude = 0.7, speed = 1.6 },
	coil = { axis = "Y", amplitude = 0.5, speed = 1.1 },
	jangle = { axis = "X", amplitude = 0.35, speed = 3.2 },
	swing = { axis = "X", amplitude = 0.4, speed = 0.9 },
	sort = { axis = "Y", amplitude = 0.3, speed = 1.0 },
}

local function startMotion()
	local t0 = os.clock()
	RunService.Heartbeat:Connect(function()
		local t = os.clock() - t0
		for _, p in ipairs(props) do
			local m = MOTION[p.kind] or MOTION.sort
			local angle = math.sin(t * m.speed + p.phase) * m.amplitude
			local c = p.base
			if m.axis == "X" then
				p.weld.C0 = c * CFrame.Angles(angle, 0, 0)
			elseif m.axis == "Y" then
				p.weld.C0 = c * CFrame.Angles(0, angle, 0)
			else
				p.weld.C0 = c * CFrame.Angles(0, 0, angle)
			end
		end
	end)
end

local function dressOne(name, cfg, model, humanoid)
	local skin, cloth, accent = cfg[1], cfg[2], cfg[3]
	local colours = model:FindFirstChildOfClass("BodyColors")
	if colours then
		colours.HeadColor3 = skin
		colours.TorsoColor3 = cloth
		colours.LeftArmColor3 = skin
		colours.RightArmColor3 = skin
		colours.LeftLegColor3 = P.timberDark
		colours.RightLegColor3 = P.timberDark
	end
	-- the rig is built from coloured parts, so paint the parts themselves
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			local n = d.Name
			if n == "Head" or string.find(n, "Arm") or string.find(n, "Hand") then
				d.Color = skin
				d.Material = Enum.Material.SmoothPlastic
			elseif string.find(n, "Torso") then
				d.Color = cloth
				d.Material = Enum.Material.Fabric
			elseif string.find(n, "Leg") or string.find(n, "Foot") then
				d.Color = P.timberDark
				d.Material = Enum.Material.Fabric
			end
		end
	end
	-- no default shirt or trousers over the new cloth
	for _, c in ipairs(model:GetChildren()) do
		if c:IsA("Shirt") or c:IsA("Pants") or c:IsA("ShirtGraphic") then
			c:Destroy()
		end
	end
	local torso = model:FindFirstChild("UpperTorso") or model:FindFirstChild("Torso")
	if torso and torso:IsA("BasePart") then
		local sash = Instance.new("Part")
		sash.Name = "Accent sash"
		sash.Size = Vector3.new(torso.Size.X + 0.06, 0.28, torso.Size.Z + 0.06)
		sash.Color = accent
		sash.Material = Enum.Material.Fabric
		sash.Anchored = false
		sash.CanCollide = false
		sash.CanQuery = false
		sash.CanTouch = false
		sash.Massless = true
		sash.CFrame = torso.CFrame * CFrame.new(0, -0.2, 0)
		sash.Parent = model
		local weld = Instance.new("Weld")
		weld.Part0 = torso
		weld.Part1 = sash
		weld.C0 = CFrame.new(0, -0.2, 0)
		weld.Parent = sash
	end
	local prop = buildProp(model, cfg[4], accent, P.timberDark)
	print(string.format("[Folk] %s dressed: skin %s, cloth %s, accent %s, prop %s, loops idle+%s",
		name, tostring(skin), tostring(cloth), tostring(accent), cfg[4], cfg[5]))
	return prop
end

-- Every one turns to the player who talks to them.
local function startFacing()
	local t = 0
	RunService.Heartbeat:Connect(function(dt)
		t += dt
		if t < 0.35 then
			return
		end
		t = 0
		local folder = workspace:FindFirstChild("TownFolk")
		if not folder then
			return
		end
		for _, model in ipairs(folder:GetChildren()) do
			local root = model:FindFirstChild("HumanoidRootPart")
			local humanoid = model:FindFirstChildOfClass("Humanoid")
			if root and humanoid and model:GetAttribute("Folk") then
				local nearest, best = nil, 12
				for _, player in ipairs(Players:GetPlayers()) do
					local ch = player.Character
					local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
					if hrp then
						local d = (hrp.Position - root.Position).Magnitude
						if d < best then
							best = d
							nearest = hrp.Position
						end
					end
				end
				if nearest then
					local look = Vector3.new(nearest.X, root.Position.Y, nearest.Z)
					if (look - root.Position).Magnitude > 0.6 then
						model:PivotTo(CFrame.lookAt(root.Position, look))
					end
				end
			end
		end
	end)
end

local started = false

function Dresser.start()
	if started then
		return
	end
	local folder = workspace:FindFirstChild("TownFolk")
	if not folder then
		print("[Folk] no TownFolk folder, nothing dressed")
		return
	end
	started = true
	props = {}
	local dressed = 0
	for _, entry in ipairs(DRESS) do
		local model = folder:FindFirstChild(entry[1])
		local humanoid = model and model:FindFirstChildOfClass("Humanoid")
		if model and humanoid then
			local cfg = { entry[3], entry[4], entry[5], entry[6], entry[7] }
			model:SetAttribute("Folk", true)
			dressOne(entry[2], cfg, model, humanoid)
			dressed += 1
		end
	end
	startMotion()
	startFacing()
	print(string.format("[Folk] %d of 9 dressed in the palette, %d props moving, facing loop on", dressed, #props))
end

return Dresser
