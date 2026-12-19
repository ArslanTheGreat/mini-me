--!nonstrict
-- ServerScriptService/BetaServer/Hoverboard
-- Pass 85: the owner's board. Gated on the real UserId, never a display name, and it is the only way in.
-- Weathered wood deck, brass rail, a faint gem glow underneath. All of it is built in code.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Board = {}

local OWNER_ID = 12141030203
-- pass 131: the board speed and the walk it returns to come from Config
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local function finitePositive(value, fallback)
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge or value <= 0 then
		return fallback
	end
	return value
end
local function finiteCFrame(cf)
	if typeof(cf) ~= "CFrame" then return false end
	local p = cf.Position
	if typeof(p) ~= "Vector3" then return false end
	local x, y, z = p.X, p.Y, p.Z
	if type(x) ~= "number" or x ~= x or x == math.huge or x == -math.huge then return false end
	if type(y) ~= "number" or y ~= y or y == math.huge or y == -math.huge then return false end
	if type(z) ~= "number" or z ~= z or z == math.huge or z == -math.huge then return false end
	return true
end
local BOARD_SPEED = finitePositive(Config.boardSpeed, 34)
local DECK_Y = -2.6

local P = {
	wood = Color3.fromRGB(104, 78, 54),
	woodDark = Color3.fromRGB(74, 56, 40),
	brass = Color3.fromRGB(168, 132, 66),
	gem = Color3.fromRGB(120, 200, 180),
}

local riding = {}
local remote = nil
-- Pass 53: the board remote refuses non-owners quietly and paces repeated presses.
local boardAt = setmetatable({}, { __mode = "k" })

function Board.isOwner(player)
	if typeof(player) == "Instance" and not player:IsA("Player") then
		return false
	end
	if typeof(player) ~= "Instance" then
		return false
	end
	return player.UserId == OWNER_ID
end

local function part(name, size, cf, colour, material, parent)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.Massless = true
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = material
	p.Parent = parent
	return p
end

local function build(cf)
	local model = Instance.new("Model")
	model.Name = "Hoverboard"

	local deck = part("Deck", Vector3.new(4.2, 0.4, 8.6), cf, P.wood, Enum.Material.WoodPlanks, model)
	deck.Massless = true
	part("Nose", Vector3.new(3.2, 0.4, 1.4), cf * CFrame.new(0, 0, -4.4), P.woodDark, Enum.Material.Wood, model)
	part("Tail", Vector3.new(3.2, 0.4, 1.2), cf * CFrame.new(0, 0, 4.4), P.woodDark, Enum.Material.Wood, model)
	for _, side in ipairs({ -1, 1 }) do
		part("Rail", Vector3.new(0.2, 0.2, 7.4), cf * CFrame.new(side * 1.9, 0.5, 0), P.brass, Enum.Material.Metal, model)
		for _, z in ipairs({ -3.2, -1.1, 1.1, 3.2 }) do
			part("Post", Vector3.new(0.18, 0.7, 0.18), cf * CFrame.new(side * 1.9, 0.2, z), P.brass, Enum.Material.Metal, model)
		end
	end
	local gem = part("Glow gem", Vector3.new(1.2, 0.2, 1.2), cf * CFrame.new(0, -0.28, 0), P.gem, Enum.Material.Neon, model)
	local light = Instance.new("PointLight")
	light.Brightness = 0.7
	light.Range = 10
	light.Color = P.gem
	light.Parent = gem
	part("Stern gem", Vector3.new(0.7, 0.16, 0.7), cf * CFrame.new(0, -0.26, 3.6), P.gem, Enum.Material.Neon, model)
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			d.Massless = true
			if d ~= deck then
				local hold = Instance.new("WeldConstraint")
				hold.Part0 = deck
				hold.Part1 = d
				hold.Parent = d
			end
		end
	end
	model.PrimaryPart = deck
	return model, deck
end

function Board.has(player)
	return Board.isOwner(player)
end

local function dropBoard(player)
	local r = riding[player]
	if not r then
		return
	end
	riding[player] = nil
	if r.diedConn then
		r.diedConn:Disconnect()
		r.diedConn = nil
	end
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if hum then
		hum.WalkSpeed = finitePositive(r.base, finitePositive(Config.walkSpeed, 18))
		hum.UseJumpPower = r.useJumpPower
		hum.JumpPower = finitePositive(r.jumpPower, 50)
	end
	if r.weld then
		r.weld:Destroy()
	end
	if r.model then
		r.model:Destroy()
	end
	player:SetAttribute("HG_Riding", false)
end

function Board.equip(player)
	if typeof(player) == "Instance" and not player:IsA("Player") then
		return false, "not yours"
	end
	if typeof(player) ~= "Instance" then
		return false, "not yours"
	end
	if not Board.isOwner(player) then
		return false, "not yours"
	end
	local c = player.Character
	if typeof(c) ~= "Instance" then
		return false, "no character"
	end
	local hr = c:FindFirstChild("HumanoidRootPart")
	local hum = c:FindFirstChildOfClass("Humanoid")
	if not hr or not hum or not hr:IsA("BasePart") then
		return false, "no character"
	end
	local health = hum.Health
	if type(health) ~= "number" or health ~= health or health <= 0 then
		return false, "no character"
	end
	if not finiteCFrame(hr.CFrame) then
		return false, "no character"
	end
	local existing = riding[player]
	if existing then
		if existing.character == c then
			return true, "already riding"
		end
		dropBoard(player)
	end
	local model, deck = build(hr.CFrame * CFrame.new(0, DECK_Y, 0))
	model.Parent = workspace
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = hr
	weld.Part1 = deck
	weld.Parent = deck
	local baseWalk = finitePositive(hum.WalkSpeed, finitePositive(Config.walkSpeed, 18))
	local jumpPower = finitePositive(hum.JumpPower, 50)
	local diedConn = nil
	if hum.Died then
		diedConn = hum.Died:Connect(function()
			local r = riding[player]
			if r and r.character == c then
				dropBoard(player)
			end
		end)
	end
	riding[player] = {
		model = model,
		weld = weld,
		character = c,
		diedConn = diedConn,
		base = baseWalk,
		useJumpPower = hum.UseJumpPower,
		jumpPower = jumpPower,
	}
	hum.WalkSpeed = BOARD_SPEED
	hum.UseJumpPower = true
	hum.JumpPower = 46
	player:SetAttribute("HG_Riding", true)
	print(string.format("[Board] %s mounted, speed %d", player.Name, hum.WalkSpeed))
	return true, "mounted"
end

function Board.unequip(player)
	if typeof(player) == "Instance" and not player:IsA("Player") then
		return false, "not riding"
	end
	if typeof(player) ~= "Instance" then
		return false, "not riding"
	end
	local r = riding[player]
	if not r then
		return false, "not riding"
	end
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if hum then
		hum.WalkSpeed = finitePositive(r.base, finitePositive(Config.walkSpeed, 18))
		hum.UseJumpPower = r.useJumpPower
		hum.JumpPower = finitePositive(r.jumpPower, 50)
	end
	dropBoard(player)
	print("[Board] dismounted")
	return true, "dismounted"
end

function Board.toggle(player)
	if riding[player] then
		return Board.unequip(player)
	end
	return Board.equip(player)
end

function Board.start()
	local old = ReplicatedStorage:FindFirstChild("HGBoard")
	if old then
		old:Destroy()
	end
	remote = Instance.new("RemoteEvent")
	remote.Name = "HGBoard"
	remote.Parent = ReplicatedStorage
	remote.OnServerEvent:Connect(function(player, action)
		if typeof(player) ~= "Instance" or not player:IsA("Player") then
			return
		end
		if type(action) ~= "string" then
			return
		end
		if not Board.isOwner(player) then
			return
		end
		local now = os.clock()
		if boardAt[player] and now - boardAt[player] < 0.25 then
			return
		end
		boardAt[player] = now
		if action == "Toggle" then
			Board.toggle(player)
		elseif action == "State" then
			player:SetAttribute("HG_Riding", riding[player] ~= nil)
		end
	end)
	local watched = {}
	local function apply(player)
		dropBoard(player)
		player:SetAttribute("HG_HasBoard", Board.isOwner(player))
		player:SetAttribute("HG_Riding", false)
		if not watched[player] then
			watched[player] = true
			player.CharacterAdded:Connect(function()
				dropBoard(player)
			end)
		end
		print(string.format("[Board] %s hasBoard=%s", player.Name, tostring(Board.isOwner(player))))
	end
	for _, player in ipairs(Players:GetPlayers()) do
		apply(player)
	end
	Players.PlayerAdded:Connect(apply)
	Players.PlayerRemoving:Connect(function(player)
		watched[player] = nil
		dropBoard(player)
	end)
end

return Board
