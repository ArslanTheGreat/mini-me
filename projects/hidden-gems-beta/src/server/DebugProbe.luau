--!nonstrict
-- ServerScriptService/BetaServer/DebugProbe
-- Pass 79: samples go into StringValues under one folder, so nothing has to be read from the log.

local Players = game:GetService("Players")
local Probe = {}

local folder = nil
local lineNo = 0

local function fresh(name)
	local old = workspace:FindFirstChild(name)
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = name
	folder.Parent = workspace
	lineNo = 0
end

local function line(text)
	lineNo += 1
	local v = Instance.new("StringValue")
	v.Name = string.format("l%04d", lineNo)
	v.Value = text
	v.Parent = folder
end

function Probe.dump()
	if not folder then
		return "no file"
	end
	local rows = {}
	local kids = folder:GetChildren()
	table.sort(kids, function(a, b)
		return a.Name < b.Name
	end)
	for _, v in ipairs(kids) do
		if v:IsA("StringValue") then
			table.insert(rows, v.Value)
		end
	end
	return table.concat(rows, "\n")
end

local function liveRoot(player)
	for _ = 1, 40 do
		local c = player.Character
		local hr = c and c:FindFirstChild("HumanoidRootPart")
		local hum = c and c:FindFirstChildOfClass("Humanoid")
		if hr and hum and hum.Health > 0 and hum:GetState() ~= Enum.HumanoidStateType.Dead then
			return hr, hum
		end
		task.wait(0.25)
	end
	return nil, nil
end

local function cards()
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("GirlCards"))
	end)
	if ok then
		return mod
	end
	return nil
end

local function walletSummary(player)
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("Wallet"))
	end)
	if not ok then
		return "wallet ?"
	end
	return mod.summary(player)
end

local function metCount(mod, player)
	local s = mod.state(player)
	local n = 0
	for _, g in ipairs(s.girls) do
		if g.met then
			n += 1
		end
	end
	return n, s
end

function Probe.walkup(girlId)
	girlId = girlId or "sable"
	fresh("HG_Log_walkup")
	local mod = cards()
	local player = Players:GetPlayers()[1]
	if not mod or not player or not player.Character then
		line("no cards module or no player")
		return "setup failed"
	end
	local finds = mod.finds()
	local target = nil
	for _, f in ipairs(finds) do
		if f.id == girlId then
			target = f
			break
		end
	end
	if not target then
		line("no spot for " .. girlId)
		return "no spot"
	end
	local root = liveRoot(player)
	if not root then
		line("no live character")
		return "no live character"
	end
	line(string.format("spot=%s at %.0f,%.0f,%.0f", girlId, target.pos.X, target.pos.Y, target.pos.Z))
	root.CFrame = CFrame.new(target.pos + Vector3.new(0, 4, 0))
	local metBefore = metCount(mod, player)
	for i = 1, 16 do
		task.wait(0.5)
		local c = player.Character
		local hr = c and c:FindFirstChild("HumanoidRootPart")
		local hum = c and c:FindFirstChildOfClass("Humanoid")
		if hr and hum then
			local met = metCount(mod, player)
			line(string.format("t=%.1f pos=%.0f,%.0f,%.0f dist=%.1f spots=%d ticks=%d met=%d hp=%.0f state=%s",
				i * 0.5, hr.Position.X, hr.Position.Y, hr.Position.Z,
				(hr.Position - target.pos).Magnitude, #mod.finds(), mod.ticks(), met, hum.Health, tostring(hum:GetState())))
		else
			local met = metCount(mod, player)
			line(string.format("t=%.1f no character ticks=%d met=%d", i * 0.5, mod.ticks(), met))
		end
	end
	local metAfter = metCount(mod, player)
	local verdict = "unknown"
	if mod.ticks() == 0 then
		verdict = "a: tick count 0, the watcher is not running"
	else
		local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		local d = hr and (hr.Position - target.pos).Magnitude or 999
		if d > 14 then
			verdict = "b: distance above 14"
		elseif metAfter <= metBefore then
			verdict = "c: distance and ticks fine but meet never called"
		else
			verdict = "d: meet was called but did not stick"
		end
	end
	line("metBefore=" .. tostring(metBefore) .. " metAfter=" .. tostring(metAfter))
	line("verdict " .. verdict)
	return verdict
end

local function creatureCount(player)
	local n, nearest, best = 0, "", 1e9
	local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not hr then
		return 0, "none"
	end
	for _, m in ipairs(workspace:GetDescendants()) do
		if m:IsA("Model") and m:FindFirstChildOfClass("Humanoid") and not m:FindFirstChild("HumanoidRootPart") == false then
			-- any character model with a root part
		end
		if m:IsA("Model") and (m.Name == "RockBeetle" or m.Name == "GlowMoth" or m.Name == "CaveBat" or string.find(m.Name, "Minion") or string.find(m.Name, "Worm") or string.find(m.Name, "Crawler")) then
			local d = (m:GetPivot().Position - hr.Position).Magnitude
			if d <= 40 then
				n += 1
				if d < best then
					best, nearest = d, m.Name
				end
			end
		end
	end
	return n, nearest
end

function Probe.seam()
	fresh("HG_Log_seam")
	local player = Players:GetPlayers()[1]
	if not player or not player.Character then
		line("no player")
		return "no player"
	end
	local seam = nil
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and string.find(d.Name, "Shard") and math.abs(d.Position.Y + 30) < 4 then
			seam = d
			break
		end
	end
	if not seam then
		line("no seam")
		return "no seam"
	end
	local spot = seam.Position + Vector3.new(-6, 2, 0)
	line(string.format("stand=%.0f,%.0f,%.0f seam=%s", spot.X, spot.Y, spot.Z, seam.Name))
	local root = liveRoot(player)
	if not root then
		line("no live character")
		return "no live character"
	end
	root.CFrame = CFrame.new(spot)
	local deaths = 0
	player.CharacterRemoving:Connect(function()
		deaths += 1
		line("character removed (death or respawn) at sample " .. tostring(deaths))
	end)
	for i = 1, 16 do
		task.wait(0.5)
		local c = player.Character
		local hr = c and c:FindFirstChild("HumanoidRootPart")
		local hum = c and c:FindFirstChildOfClass("Humanoid")
		local n, near = creatureCount(player)
		if hr and hum then
			line(string.format("t=%.1f pos=%.0f,%.0f,%.0f hp=%.0f state=%s creatures=%d near=%s",
				i * 0.5, hr.Position.X, hr.Position.Y, hr.Position.Z, hum.Health, tostring(hum:GetState()), n, near))
		else
			line(string.format("t=%.1f no character creatures=%d near=%s", i * 0.5, n, near))
		end
	end
	return "seam done"
end

function Probe.wallet()
	fresh("HG_Log_wallet")
	local player = Players:GetPlayers()[1]
	local mod = cards()
	for i = 1, 4 do
		local met = mod and metCount(mod, player) or 0
		line(string.format("t=%.1f %s met=%d", i * 0.5, walletSummary(player), met))
		task.wait(0.5)
	end
	return "wallet done"
end

return Probe
