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
local boardSpeedRaw = tonumber(Config.boardSpeed)
local BOARD_SPEED = if boardSpeedRaw and boardSpeedRaw == boardSpeedRaw and boardSpeedRaw ~= math.huge and boardSpeedRaw ~= -math.huge and boardSpeedRaw > 0 then boardSpeedRaw else 34
local DECK_Y = -2.6

local function finitePositive(value, fallback)
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n <= 0 then
		return fallback
	end
	return n
end

local P = {
	wood = Color3.fromRGB(104, 78, 54),
	woodDark = Color3.fromRGB(74, 56, 40),
	brass = Color3.fromRGB(168, 132, 66),
	gem = Color3.fromRGB(120, 200, 180),
}

local riding = {}
local remote = nil

function Board.isOwner(player)
	return player and player.UserId == OWNER_ID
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
	if r.removeConn then
		r.removeConn:Disconnect()
		r.removeConn = nil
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
	if not Board.isOwner(player) then
		return false, "not yours"
	end
	local c = player.Character
	local hr = c and c:FindFirstChild("HumanoidRootPart")
	local hum = c and c:FindFirstChildOfClass("Humanoid")
	if not hr or not hum then
		return false, "no character"
	end
	local health = tonumber(hum.Health)
	local dead = health == nil or health ~= health or health == math.huge or health == -math.huge or health <= 0
	if hum.Health <= 0 then
		dead = true
	end
	if dead then
		return false, "dead"
	end
	if riding[player] then
		return true, "already riding"
	end
	local model, deck = build(hr.CFrame * CFrame.new(0, DECK_Y, 0))
	model.Parent = workspace
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = hr
	weld.Part1 = deck
	weld.Parent = deck
	local baseWalk = finitePositive(hum.WalkSpeed, finitePositive(Config.walkSpeed, 18))
	local jumpPower = finitePositive(hum.JumpPower, 50)
	riding[player] = {
		model = model,
		weld = weld,
		character = c,
		base = baseWalk,
		useJumpPower = hum.UseJumpPower,
		jumpPower = jumpPower,
	}
	-- Pass 11 round 4: a rider who dies while mounted gets the board dropped at once, instead of
	-- leaving it welded to the corpse until respawn.
	local diedConn
	diedConn = hum.Died:Connect(function()
		if riding[player] and riding[player].character == c then
			dropBoard(player)
		end
	end)
	riding[player].diedConn = diedConn
	local removeConn
	removeConn = player.CharacterRemoving:Connect(function()
		if riding[player] and riding[player].character == c then
			dropBoard(player)
		end
	end)
	riding[player].removeConn = removeConn
	hum.WalkSpeed = BOARD_SPEED
	hum.UseJumpPower = true
	hum.JumpPower = 46
	player:SetAttribute("HG_Riding", true)
	print(string.format("[Board] %s mounted, speed %d", player.Name, hum.WalkSpeed))
	return true, "mounted"
end

function Board.unequip(player)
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

local started = false

function Board.start()
	if started then
		return
	end
	local old = ReplicatedStorage:FindFirstChild("HGBoard")
	if old then
		old:Destroy()
	end
	remote = Instance.new("RemoteEvent")
	remote.Name = "HGBoard"
	remote.Parent = ReplicatedStorage
	remote.OnServerEvent:Connect(function(player, action)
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
	started = true
end

return Board
