--!nonstrict
-- StarterPlayerScripts/BetaClient/GirlCompanions
-- Pass 60: the right way round. A chibi of the lead girl rides the right shoulder by default, and
-- her art card floats out to the right and trails behind with a slight lag, so it reads as a
-- companion showing her off. Both can show at once. B switches the floating cards, V switches the
-- chibi to a bigger carry size. Nothing here binds the right mouse button.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local CardArt = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CardArt"))
local remotes = ReplicatedStorage:WaitForChild("GirlCardRemotes")
local StateFn = remotes:WaitForChild("State")
local ChangedEv = remotes:WaitForChild("Changed")

local state = { girls = {}, party = { "miner" } }
local carry = false
local cardsOn = true

local folder = Instance.new("Folder")
folder.Name = "GirlCompanions"
folder.Parent = workspace

-- floating cards live on their own parts, so they can trail and turn
local cards = {} -- { part, gui, girlId, offset (CFrame), slot }

local chibiModel = nil

local function girlById(id)
	for _, g in ipairs(state.girls) do
		if g.id == id then
			return g
		end
	end
	return nil
end

local function root()
	local ch = player.Character
	return ch and ch:FindFirstChild("HumanoidRootPart")
end

-- ---------------------------------------------------------------- the chibi
local C = {
	skin = Color3.fromRGB(178, 142, 112),
	hair = Color3.fromRGB(56, 42, 34),
	cloth = Color3.fromRGB(120, 96, 72),
	accent = Color3.fromRGB(200, 180, 140),
}

local function part(parent, name, size, colour, cframe, material, shape)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = colour
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.CFrame = cframe
	if shape then
		p.Shape = shape
	end
	p.Parent = parent
	return p
end

-- 2 studs tall by default, 3.2 in carry size. Hair, cloth and accent come from her card.
local function buildChibi(girl, big)
	if chibiModel then
		chibiModel:Destroy()
		chibiModel = nil
	end
	local r = root()
	if not r then
		return
	end
	local data = CardArt.byId[girl.id] or {}
	local model = Instance.new("Model")
	model.Name = "ShoulderChibi"
	model.Parent = folder
	chibiModel = model

	local scale = ((data.chibiSize or 1.9) / 1.9) * (big and 1.55 or 1.0)
	local out = (big and 2.1 or 1.55) * (((girl and data.chibiSize) or 1.9) / 1.9)
	local base = r.CFrame * CFrame.new(out, 2.35, 0) * CFrame.Angles(0, math.rad(-90), 0)
	local function at(x, y, z)
		return base * CFrame.new(x * scale, y * scale, z * scale)
	end
	local skin = data.skin or C.skin
	local hair = data.hair or C.hair
	local cloth = data.cloth or C.cloth
	local accent = data.accent or data.familyColour or C.accent

	part(model, "Chibi leg", Vector3.new(0.2, 0.4, 0.2) * scale, skin, at(-0.15, -0.85, 0))
	part(model, "Chibi leg", Vector3.new(0.2, 0.4, 0.2) * scale, skin, at(0.15, -0.85, 0))
	part(model, "Chibi skirt", Vector3.new(0.72, 0.34, 0.54) * scale, data.familyColour or cloth, at(0, -0.55, 0))
	part(model, "Chibi body", Vector3.new(0.6, 0.62, 0.44) * scale, cloth, at(0, -0.2, 0))
	part(model, "Chibi collar", Vector3.new(0.66, 0.1, 0.48) * scale, accent, at(0, 0.1, 0))
	part(model, "Chibi arm", Vector3.new(0.16, 0.5, 0.16) * scale, skin, at(-0.38, -0.2, 0))
	part(model, "Chibi arm", Vector3.new(0.16, 0.5, 0.16) * scale, skin, at(0.38, -0.2, 0))
	local head = part(model, "Chibi head", Vector3.new(0.78, 0.78, 0.78) * scale, skin, at(0, 0.52, 0), nil, Enum.PartType.Ball)
	part(model, "Chibi hair", Vector3.new(0.82, 0.44, 0.82) * scale, hair, at(0, 0.74, 0), nil, Enum.PartType.Ball)
	part(model, "Chibi fringe", Vector3.new(0.8, 0.16, 0.2) * scale, hair, at(0, 0.72, -0.34))
	part(model, "Chibi fringe", Vector3.new(0.16, 0.36, 0.16) * scale, hair, at(-0.36, 0.55, -0.2))
	part(model, "Chibi fringe", Vector3.new(0.16, 0.36, 0.16) * scale, hair, at(0.36, 0.55, -0.2))
	-- eyes, so she reads as a girl and not a blob
	part(model, "Chibi eye", Vector3.new(0.07, 0.1, 0.05) * scale, Color3.fromRGB(30, 26, 30), at(-0.14, 0.54, -0.38))
	part(model, "Chibi eye", Vector3.new(0.07, 0.1, 0.05) * scale, Color3.fromRGB(30, 26, 30), at(0.14, 0.54, -0.38))
	-- her crest, small, on the back so it reads from behind in third person
	local crestColour = data.familyColour or accent
	local crest = part(model, "Chibi crest", Vector3.new(0.22, 0.22, 0.06) * scale, crestColour,
		at(0, -0.18, 0.26) * CFrame.Angles(0, 0, math.rad(45)))
	crest.Material = Enum.Material.Metal

	local light = Instance.new("PointLight")
	light.Color = accent
	light.Brightness = 0.35
	light.Range = 4
	light.Shadows = false
	light.Parent = head

	-- she sits in the air just off the shoulder and bobs
	local t0 = os.clock()
	local conn
	conn = RunService.RenderStepped:Connect(function()
		if not chibiModel or chibiModel ~= model then
			conn:Disconnect()
			return
		end
		local r2 = root()
		if not r2 then
			return
		end
		local t = os.clock() - t0
		local bob = math.sin(t * 1.9) * 0.05 * scale
		-- blink now and then, and look around slowly
		for _, d in ipairs(model:GetChildren()) do
			if d:IsA("BasePart") and d.Name == "Chibi eye" then
				local blink = (math.sin(t * 0.7) > 0.985) and 0.15 or 1
				d.Size = Vector3.new(0.07 * scale, 0.1 * scale * blink, 0.05 * scale)
			end
		end
		local base2 = r2.CFrame * CFrame.new(out, 2.35 + bob, 0) * CFrame.Angles(0, math.rad(-90), 0)
		model:PivotTo(base2)
	end)
end

-- ---------------------------------------------------------------- the floating cards
local function makeCard(slot, girl)
	local part = Instance.new("Part")
	part.Name = "Card anchor " .. slot
	part.Size = Vector3.new(0.2, 0.2, 0.2)
	part.Transparency = 1
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Parent = folder

	local gui = Instance.new("BillboardGui")
	gui.Name = "Card " .. slot
	gui.Size = UDim2.fromScale(2.6, 3.9)
	gui.AlwaysOnTop = false
	gui.LightInfluence = 0
	gui.MaxDistance = 120
	gui.Adornee = part
	gui.Parent = part
	local holder = Instance.new("Frame")
	holder.Name = "Card holder"
	holder.Size = UDim2.fromScale(1, 1)
	holder.BackgroundTransparency = 1
	holder.Parent = gui
	if girl then
		CardArt.draw(holder, CardArt.byId[girl.id] or girl, { met = girl.met, bond = (girl.bond or 0) / 100 })
	end
	return { part = part, gui = gui, slot = slot, girlId = girl and girl.id or nil }
end

-- lead card: out right and a little high. Others: further out and back, fanned.
local OFFSETS = {
	[1] = CFrame.new(3.2, 3.5, -4.4),
	[2] = CFrame.new(4.5, 3.0, -6.8),
	[3] = CFrame.new(5.7, 2.6, -8.4),
}

local function rebuildCards()
	for _, c in ipairs(cards) do
		c.part:Destroy()
	end
	cards = {}
	for i, id in ipairs(state.party) do
		local girl = girlById(id)
		if girl and i <= 3 then
			table.insert(cards, makeCard(i, girl))
		end
	end
end

local function refreshCardArt()
	for _, c in ipairs(cards) do
		local girl = girlById(c.girlId)
		local holder = c.gui:FindFirstChild("Card holder")
		if girl and holder then
			holder:ClearAllChildren()
			CardArt.draw(holder, CardArt.byId[girl.id] or girl, { met = girl.met, bond = (girl.bond or 0) / 100 })
		end
	end
end

-- ---------------------------------------------------------------- refresh
local function refresh()
	state = StateFn:InvokeServer() or state
	rebuildCards()
	refreshCardArt()
	local lead = girlById(state.party[1] or "mica") or state.girls[1]
	if lead then
		buildChibi(lead, carry)
	end
	for _, c in ipairs(cards) do
		c.gui.Enabled = cardsOn
	end
end

-- ---------------------------------------------------------------- keys
UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.B then
		cardsOn = not cardsOn
		for _, c in ipairs(cards) do
			c.gui.Enabled = cardsOn
		end
		print(string.format("[Companions] floating cards %s", cardsOn and "on" or "off"))
	elseif input.KeyCode == Enum.KeyCode.V then
		carry = not carry
		local lead = girlById(state.party[1] or "mica")
		if lead then
			buildChibi(lead, carry)
		end
		print(string.format("[Companions] chibi %s", carry and "carry size" or "shoulder size"))
	end
end)

ChangedEv.OnClientEvent:Connect(function(fresh)
	if fresh then
		state = fresh
	end
	refresh()
end)

player.CharacterAdded:Connect(function()
	task.wait(0.6)
	refresh()
end)

-- ---------------------------------------------------------------- the trail
task.spawn(function()
	state = StateFn:InvokeServer() or state
	rebuildCards()
	local lead = girlById(state.party[1] or "mica") or state.girls[1]
	if lead then
		buildChibi(lead, carry)
	end
	local smoothed = {}
	local t0 = os.clock()
	RunService.RenderStepped:Connect(function(dt)
		local r = root()
		if not r then
			return
		end
		local t = os.clock() - t0
		-- the card breathes, and only a met girl's card does
		for i, c in ipairs(cards) do
			local girl = girlById(c.girlId)
			if girl and girl.met then
				local breathe = 1 + math.sin(t * 1.1 + i) * 0.012
				c.gui.Size = UDim2.fromScale(2.6 * breathe, 3.9 * breathe)
			end
		end
		for i, c in ipairs(cards) do
			local target = r.CFrame * (OFFSETS[i] or OFFSETS[1])
			local bob = CFrame.new(0, math.sin(t * 1.5 + i) * 0.12, 0)
			target = target * bob
			local now = smoothed[c]
			if not now then
				now = target
			else
				-- a slow lerp gives the card its lag and its turn as the player runs
				now = now:Lerp(target, math.clamp(dt * 9, 0, 1))
			end
			smoothed[c] = now
			c.part.CFrame = now
		end
	end)
	print(string.format("[Companions] chibi on the shoulder, %d floating cards, cards %s, chibi %s",
		#cards, cardsOn and "on" or "off", carry and "carry" or "shoulder"))
end)
