--!nonstrict
-- ServerScriptService/BetaServer/Ride
-- Pass 169: the three shop items that move are real.
--   skates    worn on the feet, faster than a walk on the flat, and they coast to a stop
--   bike      mounted, much faster than a walk, and it takes no steep ground and no stairs
--   reli_bike mounted, faster again, and it takes rough ground and the map's normal stairs
--   hoverboard a board under the feet: a middle speed, flat ground only, and a short glide
-- The server owns all of it: ownership, the speed, the slope limit and the model. The client asks through
-- one remote and draws what the server answers. Every number comes from Config.equipment.ride.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local Save = require(script.Parent:WaitForChild("Save"))

local R = Config.equipment.ride
local WALK = 18
local IDS = { "skates", "bike", "reli_bike", "hoverboard" }
local KIND = { skates = "skates", bike = "bike", reli_bike = "bike", hoverboard = "board" }

local Ride = {}
local worn, models, coast, lastAsk, jump = {}, {}, {}, {}, {}
-- a refused slope stays refused for HOLD seconds, so one clear raycast frame cannot let a step through
local hold = {}
local HOLD = 0.2

local function finiteNumber(value, fallback)
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end
WALK = math.max(1, finiteNumber(Config.walkSpeed, 18))

local function positiveNumber(value, fallback)
	local n = finiteNumber(value, fallback)
	if n <= 0 then
		return fallback
	end
	return n
end

local function finiteVector(v)
	if typeof(v) ~= "Vector3" then
		return false
	end
	local x, y, z = v.X, v.Y, v.Z
	if type(x) ~= "number" or x ~= x or x == math.huge or x == -math.huge then return false end
	if type(y) ~= "number" or y ~= y or y == math.huge or y == -math.huge then return false end
	if type(z) ~= "number" or z ~= z or z == math.huge or z == -math.huge then return false end
	return true
end

local function finiteCFrame(cf)
	if typeof(cf) ~= "CFrame" then
		return false
	end
	return finiteVector(cf.Position)
end

local COL = {
	wood = Color3.fromRGB(96, 70, 48),
	woodDark = Color3.fromRGB(64, 48, 34),
	brass = Color3.fromRGB(176, 138, 70),
	steel = Color3.fromRGB(132, 134, 138),
	tyre = Color3.fromRGB(38, 36, 38),
	plate = Color3.fromRGB(58, 96, 92),
	gem = Color3.fromRGB(130, 214, 186),
}

local function spec(id)
	local s = R[id] or {}
	local defaults = if id == "skates" then { speed = 26, normal = 0.90, step = 1.6, probe = 4, glide = 0.85, coast = 1.1 }
		elseif id == "bike" then { speed = 34, normal = 0.94, step = 1.6, probe = 5, glide = 0, coast = 0 }
		elseif id == "reli_bike" then { speed = 42, normal = 0.72, step = 3.6, probe = 4, glide = 0, coast = 0 }
		else { speed = 30, normal = 0.995, step = 0.7, probe = 4, glide = 0.9, coast = 0.7 }
	return {
		speed = positiveNumber(s.speed, defaults.speed),
		normal = math.clamp(finiteNumber(s.normal, defaults.normal), 0.01, 1),
		step = math.max(0, finiteNumber(s.step, defaults.step)),
		probe = positiveNumber(s.probe, defaults.probe),
		glide = math.clamp(finiteNumber(s.glide, defaults.glide), 0, 1),
		coast = math.max(0, finiteNumber(s.coast, defaults.coast)),
		kind = KIND[id],
	}
end

local function part(parent, name, size, cf, colour, material, shape)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = false
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.Massless = true
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = material
	if shape then p.Shape = shape end
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function weld(to, from)
	local w = Instance.new("WeldConstraint")
	w.Part0 = to
	w.Part1 = from
	w.Parent = from
end

-- skates: a boot on each foot with four little wheels under it
local function dressSkates(ch)
	local model = Instance.new("Model")
	model.Name = "BETA_Skates"
	local put = 0
	for _, side in ipairs({ { part = "LeftFoot", sign = -1 }, { part = "RightFoot", sign = 1 } }) do
		local foot = ch:FindFirstChild(side.part)
		if foot and foot:IsA("BasePart") and finiteCFrame(foot.CFrame) then
			local base = foot.CFrame * CFrame.new(0, -0.32, -0.08)
			local boot = part(model, "Boot", Vector3.new(0.78, 0.46, 1.3), base, COL.plate, Enum.Material.Leather)
			weld(foot, boot)
			for _, dz in ipairs({ -0.42, 0.42 }) do
				for _, dx in ipairs({ -0.3, 0.3 }) do
					local wheel = part(model, "Wheel", Vector3.new(0.17, 0.17, 0.17),
						base * CFrame.new(dx, -0.28, dz), COL.steel, Enum.Material.Metal, Enum.PartType.Cylinder)
					wheel.CFrame = base * CFrame.new(dx, -0.28, dz) * CFrame.Angles(0, 0, math.rad(90))
					weld(boot, wheel)
				end
			end
			local strap = part(model, "Strap", Vector3.new(0.82, 0.12, 1.34), base * CFrame.new(0, 0.16, 0.1), COL.brass, Enum.Material.CorrodedMetal)
			weld(boot, strap)
			put += 1
		end
	end
	if put == 0 then
		model:Destroy()
		return nil
	end
	model.Parent = ch
	return model
end

-- pass 172: the hoverboard is a gem relic now: a carved stone tablet with a curved nose and tail,
-- a brass rim, one big Lumen crystal set in the middle, two floating fins at the back and a soft hover
-- glow under it. 16 parts, all welded to the root. The ride numbers are untouched.
local function dressBoard(ch)
	local root = ch:FindFirstChild("HumanoidRootPart")
	if not root then return nil end
	local model = Instance.new("Model")
	model.Name = "BETA_Board"
	local base = root.CFrame * CFrame.new(0, -2.1, 0)

	local STONE = Color3.fromRGB(66, 74, 78)
	local STONE_LIGHT = Color3.fromRGB(84, 92, 94)
	local GOLD = Color3.fromRGB(198, 162, 92)
	local BRASS = Color3.fromRGB(156, 122, 66)
	local LUMEN = Color3.fromRGB(120, 224, 230)
	local CORE = Color3.fromRGB(214, 252, 255)
	local WARM = Color3.fromRGB(255, 206, 142)

	local deck = part(model, "Deck", Vector3.new(1.6, 0.14, 3.0), base, STONE, Enum.Material.Limestone)
	weld(root, deck)

	-- nose and tail lift in two short steps, so the tablet reads as a curve and not a plank
	for _, flip in ipairs({ 0, math.pi }) do
		local endCF = base * CFrame.Angles(0, flip, 0)
		local mid = part(model, "DeckLift", Vector3.new(1.5, 0.12, 0.62),
			endCF * CFrame.new(0, 0.11, 1.80) * CFrame.Angles(math.rad(-16), 0, 0), STONE_LIGHT, Enum.Material.Limestone)
		weld(deck, mid)
		local tip = part(model, "DeckTip", Vector3.new(1.26, 0.10, 0.42),
			endCF * CFrame.new(0, 0.33, 2.26) * CFrame.Angles(math.rad(-38), 0, 0), STONE_LIGHT, Enum.Material.Limestone)
		weld(deck, tip)
	end

	-- thin brass rim down both edges and across both ends
	for _, side in ipairs({ -1, 1 }) do
		weld(deck, part(model, "Rim", Vector3.new(0.09, 0.10, 3.04), base * CFrame.new(side * 0.795, 0.01, 0), GOLD, Enum.Material.Metal))
	end
	for _, dz in ipairs({ -1.49, 1.49 }) do
		weld(deck, part(model, "Rim", Vector3.new(1.54, 0.10, 0.09), base * CFrame.new(0, 0.01, dz), GOLD, Enum.Material.Metal))
	end

	-- the relic: a brass collar and one big crystal, turned so it cuts like a gem from above
	weld(deck, part(model, "Collar", Vector3.new(0.98, 0.06, 1.2), base * CFrame.new(0, 0.075, 0), BRASS, Enum.Material.Metal))
	local gem = part(model, "Gem", Vector3.new(0.46, 0.38, 0.66),
		base * CFrame.new(0, 0.27, 0) * CFrame.Angles(0, math.rad(45), 0), LUMEN, Enum.Material.Glass)
	gem.Transparency = 0.2
	weld(deck, gem)
	weld(gem, part(model, "GemCore", Vector3.new(0.22, 0.26, 0.34), base * CFrame.new(0, 0.27, 0), CORE, Enum.Material.Neon))
	local spike = part(model, "GemSpike", Vector3.new(0.34, 0.34, 0.34),
		base * CFrame.new(0, 0.52, 0) * CFrame.Angles(math.rad(38), math.rad(45), 0), LUMEN, Enum.Material.Glass)
	spike.Transparency = 0.25
	weld(gem, spike)

	-- two fin plates floating under the back, angled out
	for _, side in ipairs({ -1, 1 }) do
		weld(deck, part(model, "Fin", Vector3.new(0.5, 0.07, 0.86),
			base * CFrame.new(side * 0.62, -0.2, -1.42) * CFrame.Angles(math.rad(12), 0, side * math.rad(-22)),
			STONE_LIGHT, Enum.Material.Limestone))
	end

	-- the hover: a faint pane under the deck, and a warm light inside the gem
	local glow = part(model, "HoverGlow", Vector3.new(1.26, 0.06, 3.06), base * CFrame.new(0, -0.19, 0), LUMEN, Enum.Material.Neon)
	glow.Transparency = 0.55
	weld(deck, glow)

	local light = Instance.new("PointLight")
	light.Name = "RideLight"
	light.Color = WARM
	light.Range = 8
	light.Brightness = 1.15
	light.Shadows = false
	light.Parent = gem

	model.PrimaryPart = deck
	model.Parent = ch
	return model
end

-- bike and reli-bike: two wheels, a frame, a saddle and a bar, welded under the rider
local function dressBike(ch, id)
	local root = ch:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") or not finiteCFrame(root.CFrame) then return nil end
	local fancy = id == "reli_bike"
	local model = Instance.new("Model")
	model.Name = "BETA_Ride"
	local base = root.CFrame * CFrame.new(0, -1.9, 0)
	local frame = part(model, "Frame", Vector3.new(0.34, 0.34, 3.1), base, if fancy then COL.brass else COL.wood, Enum.Material.Wood)
	weld(root, frame)
	for _, z in ipairs({ -1.6, 1.6 }) do
		local wheel = part(model, "Wheel", Vector3.new(0.2, 1.5, 1.5), base * CFrame.new(0, -0.42, z), COL.tyre, Enum.Material.Rubber, Enum.PartType.Cylinder)
		wheel.CFrame = base * CFrame.new(0, -0.42, z) * CFrame.Angles(0, 0, math.rad(90))
		weld(frame, wheel)
		local hub = part(model, "Hub", Vector3.new(0.24, 0.28, 0.28), base * CFrame.new(0, -0.42, z), COL.steel, Enum.Material.Metal, Enum.PartType.Cylinder)
		hub.CFrame = base * CFrame.new(0, -0.42, z) * CFrame.Angles(0, 0, math.rad(90))
		weld(frame, hub)
	end
	weld(frame, part(model, "Saddle", Vector3.new(0.9, 0.24, 0.66), base * CFrame.new(0, 0.42, -0.9), COL.woodDark, Enum.Material.Wood))
	weld(frame, part(model, "Bar", Vector3.new(2.1, 0.2, 0.2), base * CFrame.new(0, 1.0, 1.3), COL.steel, Enum.Material.Metal))
	weld(frame, part(model, "Stem", Vector3.new(0.22, 1.0, 0.22), base * CFrame.new(0, 0.5, 1.3), COL.steel, Enum.Material.Metal))
	weld(frame, part(model, "Crank", Vector3.new(0.5, 0.2, 0.2), base * CFrame.new(0, -0.1, 0), COL.brass, Enum.Material.CorrodedMetal))
	if fancy then
		local gem = part(model, "Gem", Vector3.new(0.3, 0.3, 0.3), base * CFrame.new(0, 0.66, 0.2), COL.gem, Enum.Material.Neon)
		weld(frame, gem)
		local light = Instance.new("PointLight")
		light.Name = "RideLight"
		light.Color = COL.gem
		light.Range = 12
		light.Brightness = 1.1
		light.Shadows = false
		light.Parent = gem
	end
	model.PrimaryPart = frame
	model.Parent = ch
	return model
end

-- the ground under the rider, and the ground a little ahead along the move direction
local function clear(ch, hum, s)
	local root = ch:FindFirstChild("HumanoidRootPart")
	if not root then return false, "no root" end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { ch }
	params.RespectCanCollide = true
	local rp = root.Position
	if type(rp.X) ~= "number" or rp.X ~= rp.X or rp.X == math.huge or rp.X == -math.huge
		or type(rp.Y) ~= "number" or rp.Y ~= rp.Y or rp.Y == math.huge or rp.Y == -math.huge
		or type(rp.Z) ~= "number" or rp.Z ~= rp.Z or rp.Z == math.huge or rp.Z == -math.huge then
		return false, "bad root"
	end
	local under = workspace:Raycast(root.Position, -Vector3.yAxis * R.depth, params)
	if not under then return false, "no floor" end
	local flat = under.Normal.Y
	if flat < s.normal then return false, flat end
	local dir = hum.MoveDirection
	if dir.Magnitude < 0.1 then return true, flat end
	local ahead = workspace:Raycast(root.Position + dir.Unit * s.probe + Vector3.yAxis * R.lift, -Vector3.yAxis * R.depth, params)
	if ahead then
		if ahead.Normal.Y < s.normal then return false, ahead.Normal.Y end
		local rise = ahead.Position.Y - under.Position.Y
		if rise > s.step then return false, rise end
	elseif s.kind == "board" then
		return false, "no ground ahead"
	else
		return false, "no ground ahead"
	end
	return true, flat
end

local function restore(player)
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if not hum then return end
	local saved = jump[player]
	local savedWalk = WALK
	if saved then
		savedWalk = finiteNumber(saved.walk, WALK)
		hum.UseJumpPower = saved.useJump
		hum.JumpPower = finiteNumber(saved.jumpPower, 50)
		hum.JumpHeight = finiteNumber(saved.jumpHeight, 0)
		jump[player] = nil
	end
	hum.WalkSpeed = savedWalk
	local rawBase = hum:GetAttribute("BETA_RideHipBase")
	if rawBase ~= nil then
		hum.HipHeight = finiteNumber(rawBase, finiteNumber(hum.HipHeight, 0))
		hum:SetAttribute("BETA_RideHipBase", nil)
	end
end

function Ride.drop(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	local model = models[player]
	if model then
		model:Destroy()
		models[player] = nil
	end
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	local hasBase = hum and hum:GetAttribute("BETA_RideHipBase") ~= nil
	if worn[player] or jump[player] or hasBase then
		worn[player] = nil
		restore(player)
	end
	coast[player] = nil
	hold[player] = nil
	player:SetAttribute("HG_Ride", nil)
	player:SetAttribute("HG_RideSpeed", nil)
	player:SetAttribute("HG_RideWhy", nil)
	player:SetAttribute("HG_RideBlocked", false)
	player:SetAttribute("HG_Gliding", false)
end
Ride.unmount = Ride.drop

function Ride.mount(player, id)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return false, "No such ride"
	end
	if type(id) ~= "string" or not KIND[id] then
		return false, "No such ride"
	end
	local s = spec(id)
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	local health = hum and hum.Health
	if not (hum and root and root:IsA("BasePart")) or type(health) ~= "number" or health ~= health or health <= 0 then
		return false, "Wait for your character"
	end
	if not finiteCFrame(root.CFrame) then
		return false, "Wait for your character"
	end
	if worn[player] then
		Ride.drop(player)
	end
	worn[player] = id
	local model = if s.kind == "skates" then dressSkates(ch) elseif s.kind == "board" then dressBoard(ch) else dressBike(ch, id)
	if not model then
		worn[player] = nil
		return false, "Could not dress you"
	end
	models[player] = model
	if s.kind == "skates" then
		jump[player] = { walk = finiteNumber(hum.WalkSpeed, WALK) }
		hum.WalkSpeed = s.speed
	else
		jump[player] = { useJump = hum.UseJumpPower, jumpPower = finiteNumber(hum.JumpPower, 50), jumpHeight = finiteNumber(hum.JumpHeight, 0), walk = finiteNumber(hum.WalkSpeed, WALK) }
		hum.UseJumpPower = false
		hum.JumpHeight = 0
		local rawBase = hum:GetAttribute("BETA_RideHipBase")
		local base = finiteNumber(rawBase, nil)
		if base == nil then
			base = finiteNumber(hum.HipHeight, 0)
			hum:SetAttribute("BETA_RideHipBase", base)
		end
		hum.HipHeight = base + (if s.kind == "board" then finiteNumber(R.boardLift, 0.35) else finiteNumber(R.seat, 1.0))
		hum.WalkSpeed = s.speed
	end
	player:SetAttribute("HG_RideBlocked", false)
	player:SetAttribute("HG_RideWhy", nil)
	player:SetAttribute("HG_Gliding", false)
	player:SetAttribute("HG_Ride", id)
	player:SetAttribute("HG_RideSpeed", s.speed)
	print(string.format("[Ride] %s on %s, speed %d", player.Name, id, s.speed))
	return true, id
end

function Ride.toggle(player, id)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then return false, "No such ride" end
	if type(id) ~= "string" or not KIND[id] then return false, "No such ride" end
	local now = os.clock()
	if (lastAsk[player] or 0) > now then return false, "Wait a moment" end
	local gap = math.max(0, finiteNumber(R.gap, 0.4))
	lastAsk[player] = now + gap
	if worn[player] == id then
		Ride.drop(player)
		return true, "off"
	end
	local p = Save.profile(player)
	if type(p) ~= "table" or type(p.inventory) ~= "table" then
		return false, "You do not own that"
	end
	if (p.inventory[id] or 0) <= 0 then return false, "You do not own that" end
	if worn[player] then Ride.drop(player) end
	return Ride.mount(player, id)
end

function Ride.state(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return { riding = nil, owned = {}, walk = WALK, speed = WALK, gliding = false }
	end
	local ok, p = pcall(Save.profile, player)
	if not ok or type(p) ~= "table" or type(p.inventory) ~= "table" then
		p = { inventory = {} }
	end
	local owned = {}
	for _, id in ipairs(IDS) do
		local count = p.inventory[id]
		owned[id] = type(count) == "number" and count == count and count > 0
	end
	local riding = worn[player]
	if riding ~= nil and (type(riding) ~= "string" or not KIND[riding]) then
		riding = nil
	end
	return {
		riding = riding,
		owned = owned,
		walk = WALK,
		speed = if riding then spec(riding).speed else WALK,
		gliding = player:GetAttribute("HG_Gliding") == true,
	}
end

-- a short hold on the character after a buy or a use, so the player sees what they paid for
function Ride.focus(player, name)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	local focus = finiteNumber(tonumber(player:GetAttribute("HG_Focus")) or 0, 0) + 1
	player:SetAttribute("HG_FocusItem", tostring(name or ""))
	player:SetAttribute("HG_Focus", focus)
end

function Ride.start()
	local folder = ReplicatedStorage:FindFirstChild("ShopRemotes")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "ShopRemotes"
		folder.Parent = ReplicatedStorage
	end
	local prev = folder:FindFirstChild("Ride")
	if prev then prev:Destroy() end
	local fn = Instance.new("RemoteFunction")
	fn.Name = "Ride"
	fn.Parent = folder
	fn.OnServerInvoke = function(player, id)
		if typeof(player) ~= "Instance" or not player:IsA("Player") then
			return { line = "No such ride" }
		end
		if id ~= nil and type(id) ~= "string" then
			return { line = "No such ride" }
		end
		local line = nil
		if id ~= nil then
			local ok, why = Ride.toggle(player, id)
			line = why
			if ok then
				pcall(function()
					Save.toast(player, why)
				end)
				pcall(function()
					Ride.focus(player, id)
				end)
			end
		end
		local state = Ride.state(player)
		state.line = line
		return state
	end

	RunService.Heartbeat:Connect(function()
		for player, id in worn do
			local ch = player.Character
			local hum = ch and ch:FindFirstChildOfClass("Humanoid")
			local root = ch and ch:FindFirstChild("HumanoidRootPart")
			local health = hum and hum.Health
			if not (hum and root and root:IsA("BasePart")) or type(health) ~= "number" or health ~= health or health <= 0 then
				Ride.drop(player)
				continue
			end
			local s = spec(id)
			local ok, why = clear(ch, hum, s)
			local nowHold = os.clock()
			if not ok then hold[player] = nowHold + HOLD end
			local stuck = (hold[player] or 0) > nowHold
			-- the client's own sprint writes WalkSpeed too, so the server keeps writing its own answer
			hum.WalkSpeed = if ok and not stuck then s.speed else 0
			-- a blocked ride also gives up its slide: without this, the speed it already has carries it up
			-- the step the slope check just refused
			if not ok or stuck then
				local hr = ch:FindFirstChild("HumanoidRootPart")
				if hr then
					local v = hr.AssemblyLinearVelocity
					hr.AssemblyLinearVelocity = Vector3.new(0, v.Y, 0)
				end
			end
			player:SetAttribute("HG_RideBlocked", not ok)
			player:SetAttribute("HG_RideWhy", if ok then "clear" else tostring(why))
			if s.coast then
				local dir = hum.MoveDirection
				local now = os.clock()
				if dir.Magnitude > 0.1 then
					coast[player] = { dir = dir.Unit, fade = now + s.coast }
					player:SetAttribute("HG_Gliding", false)
				elseif coast[player] and now < coast[player].fade and ok and not stuck then
					hum:Move(coast[player].dir, false)
					hum.WalkSpeed = s.speed * s.glide
					player:SetAttribute("HG_Gliding", true)
				else
					coast[player] = nil
					player:SetAttribute("HG_Gliding", false)
				end
			end
		end
	end)

	local function watchPlayer(player)
		player.CharacterAdded:Connect(function()
			Ride.drop(player)
			lastAsk[player] = nil
		end)
	end
	for _, player in ipairs(Players:GetPlayers()) do
		watchPlayer(player)
	end
	Players.PlayerAdded:Connect(watchPlayer)
	Players.PlayerRemoving:Connect(function(player)
		Ride.drop(player)
		worn[player] = nil
		models[player] = nil
		coast[player] = nil
		lastAsk[player] = nil
		hold[player] = nil
		jump[player] = nil
	end)
	print(string.format("[Ride] ready: skates %d, bike %d, reli-bike %d, walk %d", R.skates.speed, R.bike.speed, R.reli_bike.speed, WALK))
	return "Ride ready"
end

return Ride
