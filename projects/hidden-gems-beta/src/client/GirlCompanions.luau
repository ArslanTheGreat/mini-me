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

-- ---------------------------------------------------------------- the chibi (pass 86 rebuild)
-- A shoulder chibi is a silhouette, not a small character. Head bigger than the torso, stubby plump
-- legs, chunky faceted hair with one bold lock, two eyes and one mark, one prop (the brass lantern),
-- two shared colours plus her gem as the accent. Everything that makes her HER comes from her row.
local C = {
	slate = Color3.fromRGB(96, 104, 112),
	cream = Color3.fromRGB(226, 216, 196),
	boot = Color3.fromRGB(74, 56, 40),
	brass = Color3.fromRGB(168, 132, 66),
	amber = Color3.fromRGB(214, 150, 60),
	eyeDark = Color3.fromRGB(34, 30, 34),
	eyeLight = Color3.fromRGB(250, 248, 240),
}

local function chibiPart(parent, name, size, colour, cf, material)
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
	p.CFrame = cf
	p.Parent = parent
	return p
end

-- her hair shape by name, so 43 girls are not one body
local function hairShape(name)
	local n = string.lower(name or "")
	if string.find(n, "bun") then return "bun" end
	if string.find(n, "braid") then return "braid" end
	if string.find(n, "twin") or string.find(n, "tail") then return "twin" end
	if string.find(n, "long") or string.find(n, "wave") then return "long" end
	if string.find(n, "crop") or string.find(n, "short") then return "crop" end
	return "bob"
end

local chibi = nil -- { model, girl, state, since, idle, pose, arms = {}, legs = {}, head, lantern, base }
local cheerUntil = 0
local lastShards = nil
local function setState(name)
	if not chibi then return end
	if chibi.state == name then return end
	chibi.state = name
	chibi.since = os.clock()
end

local function buildChibi(girl, big)
	if chibi then
		chibi.model:Destroy()
		chibi = nil
	end
	local r = root()
	if not r then return end
	local data = CardArt.byId[girl.id] or {}
	local model = Instance.new("Model")
	model.Name = "ShoulderChibi"
	model.Parent = folder

	local scale = (big and 1.5 or 1.0) * (((data.chibiSize or 1.9) / 1.9) ^ 0.5)
	local hair = data.hair or Color3.fromRGB(86, 58, 40)
	local hairDark = hair:Lerp(Color3.fromRGB(0, 0, 0), 0.18)
	local skin = data.skin or Color3.fromRGB(226, 190, 158)
	local accent = data.accent or data.familyColour or C.amber
	local eye = data.eye or accent
	local shape = hairShape(girl.hairName)

	-- her own measurements in a local frame, origin at her feet
	local function at(x, y, z)
		return CFrame.new(x * scale, y * scale, z * scale)
	end
	local function box(name, w, h, d, colour, x, y, z, mat)
		return chibiPart(model, name, Vector3.new(w, h, d) * scale, colour, at(x, y, z), mat)
	end

	-- legs: short, plump, boots
	box("Chibi leg", 0.26, 0.30, 0.26, skin, -0.16, 0.28, 0)
	box("Chibi leg", 0.26, 0.30, 0.26, skin, 0.16, 0.28, 0)
	box("Chibi boot", 0.30, 0.16, 0.34, C.boot, -0.16, 0.10, 0.02)
	box("Chibi boot", 0.30, 0.16, 0.34, C.boot, 0.16, 0.10, 0.02)
	-- tunic, no chest shape: one slab, cream apron over slate
	box("Chibi body", 0.62, 0.56, 0.40, C.slate, 0, 0.62, 0)
	box("Chibi apron", 0.40, 0.42, 0.06, C.cream, 0, 0.58, -0.21)
	-- collar, her gem on it
	box("Chibi collar", 0.64, 0.08, 0.42, C.cream, 0, 0.92, 0)
	local gem = box("Chibi gem", 0.12, 0.12, 0.08, accent, 0, 0.86, -0.22, Enum.Material.Neon)
	-- arms
	local armL = box("Chibi arm L", 0.16, 0.40, 0.16, C.slate, -0.40, 0.66, 0)
	local armR = box("Chibi arm R", 0.16, 0.40, 0.16, C.slate, 0.40, 0.66, 0)
	box("Chibi glove L", 0.17, 0.14, 0.17, C.cream, -0.40, 0.44, 0)
	box("Chibi glove R", 0.17, 0.14, 0.17, C.cream, 0.40, 0.44, 0)
	-- head: bigger than the torso, the whole point
	local head = box("Chibi head", 0.86, 0.80, 0.78, skin, 0, 1.42, 0)
	-- chunky faceted hair, the boldest shape on the chibi
	box("Chibi hair cap", 0.94, 0.42, 0.86, hair, 0, 1.76, 0, Enum.Material.SmoothPlastic)
	box("Chibi fringe", 0.86, 0.18, 0.16, hair, 0, 1.62, -0.40)
	box("Chibi fringe side", 0.16, 0.34, 0.20, hairDark, -0.40, 1.50, -0.24)
	box("Chibi fringe side", 0.16, 0.34, 0.20, hairDark, 0.40, 1.50, -0.24)
	if shape == "long" then
		box("Chibi hair back", 0.72, 0.60, 0.22, hair, 0, 1.42, 0.42)
	elseif shape == "bun" then
		box("Chibi hair bun", 0.34, 0.34, 0.34, hairDark, 0, 2.02, 0.14)
	elseif shape == "twin" then
		box("Chibi tail", 0.20, 0.40, 0.20, hair, -0.52, 1.56, 0.10)
		box("Chibi tail", 0.20, 0.40, 0.20, hair, 0.52, 1.56, 0.10)
	elseif shape == "braid" then
		box("Chibi braid", 0.20, 0.54, 0.20, hairDark, 0.34, 1.30, 0.40)
	elseif shape == "crop" then
		box("Chibi hair back", 0.80, 0.24, 0.40, hairDark, 0, 1.62, 0.34)
	end
	-- one bold lock, always: this is the silhouette tell
	box("Chibi lock", 0.14, 0.44, 0.14, hair, 0.30, 1.86, -0.34, Enum.Material.SmoothPlastic)
	-- eyes: one dark almond each and one highlight, her own colour, no brows
	local eyeL = box("Chibi eye", 0.13, 0.17, 0.05, eye, -0.19, 1.40, -0.40)
	local eyeR = box("Chibi eye", 0.13, 0.17, 0.05, eye, 0.19, 1.40, -0.40)
	box("Chibi eye light", 0.05, 0.06, 0.03, C.eyeLight, -0.22, 1.45, -0.42)
	box("Chibi eye light", 0.05, 0.06, 0.03, C.eyeLight, 0.16, 1.45, -0.42)
	-- her one mark
	box("Chibi mark", 0.05, 0.05, 0.03, hairDark, -0.26, 1.30, -0.40)
	box("Chibi mouth", 0.10, 0.03, 0.03, hairDark, 0, 1.26, -0.41)
	-- one prop: the brass lantern, held in her right glove
	local lantern = chibiPart(model, "Chibi lantern", Vector3.new(0.22, 0.26, 0.22) * scale, C.brass, at(0.46, 0.30, -0.10), Enum.Material.Metal)
	chibiPart(model, "Chibi lantern glass", Vector3.new(0.14, 0.18, 0.14) * scale, C.amber, at(0.46, 0.29, -0.10), Enum.Material.Neon)
	local light = Instance.new("PointLight")
	light.Color = C.amber
	light.Brightness = 0.45
	light.Range = 6
	light.Shadows = false
	light.Parent = lantern

	chibi = {
		model = model, girl = girl, head = head, gem = gem, lantern = lantern, light = light,
		arms = { armL, armR }, eyes = { eyeL, eyeR }, scale = scale,
		state = "Sit", since = os.clock(), idle = os.clock(), patrol = 0,
	}
end

-- the small behaviour brain: Sit, Stand, Patrol, Lean, Wave, Cheer, Huddle
local function poseFor(name, t, moving)
	local bob = moving and math.sin(t * 9) * 0.04 or math.sin(t * 1.6) * 0.015
	local lean = moving and 0.10 or 0
	return bob, lean
end

task.spawn(function()
	RunService.RenderStepped:Connect(function()
		if not chibi then return end
		local r = root()
		local ch = player.Character
		local hum = ch and ch:FindFirstChildOfClass("Humanoid")
		if not r or not hum then return end
		local now = os.clock()
		local moving = hum.MoveDirection.Magnitude > 0.1
		if moving then chibi.idle = now end
		-- reactions
		local shards = player:GetAttribute("BETA_Shards")
		if shards and lastShards and shards > lastShards then
			cheerUntil = now + 1.2
		end
		lastShards = shards or lastShards
		if hum.Health < 30 then
			setState("Huddle")
		elseif now < cheerUntil then
			setState("Cheer")
		elseif moving then
			setState("Sit")
		elseif now - chibi.idle > 12 then
			if now - chibi.since < 4 then setState("Patrol") else setState("Lean") end
		else
			setState("Stand")
		end
		local s = chibi.state
		local t = now - chibi.since
		local bob, lean = poseFor(s, t, moving)
		local hop = 0
		if s == "Cheer" then
			hop = math.abs(math.sin(t * 6)) * 0.22
		elseif s == "Patrol" then
			hop = math.abs(math.sin(t * 8)) * 0.04
			lean = math.sin(t * 3) * 0.12
		elseif s == "Huddle" then
			hop = -0.06
		end
		-- Feet on the shoulder, one hand on his head. The seat is measured from the right shoulder joint in the
		-- character's own space, so it holds for a blocky body too: no fixed height above the root. A fixed
		-- 1.30 across and 2.16 up put her at the neck, half inside the hair, in every frame the owner saw.
		local arm = ch:FindFirstChild("RightUpperArm")
		local seat
		if arm and arm:IsA("BasePart") then
			seat = arm.CFrame * CFrame.new(0, arm.Size.Y * 0.5 + 0.10, 0)
		else
			local humanoid = ch:FindFirstChildOfClass("Humanoid")
			local height = if humanoid then humanoid.HipHeight + 2.0 else 2.0
			seat = r.CFrame * CFrame.new(0.55, height - 0.55, 0)
		end
		local socket = seat * CFrame.Angles(0, math.rad(-90), 0)
		local tilt = CFrame.Angles(math.rad(lean * 30), 0, math.rad(-6 + lean * 20))
		chibi.model:PivotTo(socket * CFrame.new(0, bob + hop, 0) * tilt)
		-- the hand that rests on his head, unless she is cheering or waving
		local hand = chibi.arms[2]
		local reach = if s == "Cheer" or s == "Wave" then 1 else 0
		hand.CFrame = chibi.model:GetPivot() * CFrame.new(0.40, 0.62 + reach * 0.30, -0.10) * CFrame.Angles(math.rad(-40 * reach), 0, 0)
		chibi.arms[1].CFrame = chibi.model:GetPivot() * CFrame.new(-0.40, 0.62 + reach * 0.26, -0.06)
		-- the lantern swings, and it dims when she huddles
		local sway = math.sin(now * 2.2) * 0.05
		chibi.lantern.CFrame = (chibi.arms[2].CFrame) * CFrame.new(0.06, -0.16 + sway, 0)
		local glow = if s == "Huddle" then 0.12 else 0.45
		local glass = chibi.model:FindFirstChild("Chibi lantern glass")
		if glass then glass.CFrame = chibi.lantern.CFrame end
		chibi.light.Brightness = glow
	end)
end)

print(string.format("[Companions] chibi rebuilt: per girl hair shape and eyes, one lantern, states Sit Stand Patrol Lean Wave Cheer Huddle"))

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
