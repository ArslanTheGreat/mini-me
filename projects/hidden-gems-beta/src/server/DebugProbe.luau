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


-- ---------------------------------------------------------------- pass 80: catch the death
function Probe.damage()
	fresh("HG_Log_damage")
	local words = { "kill", "damage", "lava", "abyss", "void", "reset", "spike", "hurt" }
	local cavern = workspace:FindFirstChild("VillageCavern")
	local found, off = 0, 0
	if cavern then
		for _, d in ipairs(cavern:GetDescendants()) do
			local n = string.lower(d.Name)
			local pn = d.Parent and string.lower(d.Parent.Name) or ""
			local hit = false
			for _, w in ipairs(words) do
				if string.find(n, w) or string.find(pn, w) then
					hit = true
					break
				end
			end
			if hit and d:IsA("BasePart") then
				found += 1
				line(string.format("%s at %.0f,%.0f,%.0f touch=%s", d:GetFullName(), d.Position.X, d.Position.Y, d.Position.Z, tostring(d.CanTouch)))
				if d.Position.Y < -2 and d.Position.Y > -60 then
					d.CanTouch = false
					off += 1
				end
			end
		end
	end
	line(string.format("damage-like parts %d, switched touch off on %d in the timber tier", found, off))
	return "damage done"
end

function Probe.death()
	fresh("HG_Log_death")
	local player = Players:GetPlayers()[1]
	if not player then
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
	local origin = seam.Position + Vector3.new(-6, 6, 0)
	line(string.format("seam %s at %.0f,%.0f,%.0f", seam.Name, seam.Position.X, seam.Position.Y, seam.Position.Z))

	-- every ray from the stand point, 2 studs and 10 studs
	local dirs = {
		{ "up", Vector3.new(0, 1, 0) }, { "down", Vector3.new(0, -1, 0) },
		{ "east", Vector3.new(1, 0, 0) }, { "west", Vector3.new(-1, 0, 0) },
		{ "north", Vector3.new(0, 0, -1) }, { "south", Vector3.new(0, 0, 1) },
	}
	for _, d in ipairs(dirs) do
		local hit = workspace:Raycast(origin, d[2] * 10)
		line(string.format("ray %s -> %s", d[1], hit and string.format("%s (%.0f,%.0f,%.0f) at %.1f", hit.Instance.Name, hit.Position.X, hit.Position.Y, hit.Position.Z, hit.Distance) or "nothing within 10"))
	end
	local ground = workspace:Raycast(seam.Position + Vector3.new(0, 30, 0), Vector3.new(0, -60, 0))
	local placeY = ground and (ground.Position.Y + 4) or (seam.Position.Y + 4)
	line(string.format("ground under the seam: %s, placing at y %.1f", ground and ground.Instance.Name or "none", placeY))

	-- events first, then place
	local hum = nil
	local function watch(character)
		local h = character:FindFirstChildOfClass("Humanoid")
		if h then
			hum = h
			h.Died:Connect(function()
				local tb = debug.traceback()
				line("DIED at " .. string.format("%.2f", os.clock()) .. " tb=" .. string.gsub(tb, "\n", " / "))
			end)
			h.HealthChanged:Connect(function(newHp)
				line(string.format("HealthChanged %.0f", newHp))
			end)
		end
	end
	if player.Character then
		watch(player.Character)
	end
	player.CharacterAdded:Connect(function(c)
		line("CharacterAdded")
		watch(c)
	end)
	player.CharacterRemoving:Connect(function()
		line("CharacterRemoving")
	end)

	local root = liveRoot(player)
	if not root then
		line("no live character")
		return "no live character"
	end
	line("placing now")
	root.CFrame = CFrame.new(seam.Position.X - 6, placeY, seam.Position.Z)
	for i = 1, 24 do
		task.wait(0.25)
		local c = player.Character
		local hr = c and c:FindFirstChild("HumanoidRootPart")
		local h = c and c:FindFirstChildOfClass("Humanoid")
		if hr and h then
			line(string.format("t=%.2f pos=%.1f,%.1f,%.1f hp=%.0f state=%s", i * 0.25, hr.Position.X, hr.Position.Y, hr.Position.Z, h.Health, tostring(h:GetState())))
		else
			line(string.format("t=%.2f no character", i * 0.25))
		end
	end
	return "death probe done"
end


-- ---------------------------------------------------------------- pass 80: the loop
function Probe.loop()
	fresh("HG_Log_loop")
	local player = Players:GetPlayers()[1]
	if not player then
		line("no player")
		return "no player"
	end
	local W = require(script.Parent:WaitForChild("Wallet"))
	local Mining = require(script.Parent:WaitForChild("PhysicalMining"))
	local Cutting = require(script.Parent:WaitForChild("CuttingHouse"))
	local Save_ = require(script.Parent:WaitForChild("Save")).new and require(script.Parent:WaitForChild("Save")) or nil
	local mod = cards()
	local seam = nil
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and string.find(d.Name, "Shard") and math.abs(d.Position.Y + 30) < 5 then
			seam = d
			break
		end
	end
	if not seam then
		line("no seam")
		return "no seam"
	end
	local function profile()
		local ok, p = pcall(function()
			return require(script.Parent:WaitForChild("Save"))().profile(player)
		end)
		return ok and p or nil
	end
	local function state(tag)
		local p = profile()
		local met = mod and metCount(mod, player) or 0
		local cores = p and p.cores and #p.cores or 0
		local bond = p and (p.bond or p.bonds or p.bondShards) or "?"
		line(string.format("%s %s cores=%d bond=%s met=%d", tag, W.summary(player), cores, tostring(bond), met))
		return (p and p.cores and #p.cores or 0), met
	end
	local root = liveRoot(player)
	if not root then
		line("no live character")
		return "no live character"
	end
	-- a fresh spawn overwrites the first placement, so place again until it holds
	local stand = CFrame.new(seam.Position.X - 5, seam.Position.Y + 2.5, seam.Position.Z)
	for attempt = 1, 12 do
		local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if hr and (hr.Position - stand.Position).Magnitude < 6 then
			line(string.format("placement held on attempt %d", attempt))
			break
		end
		if hr then
			hr.CFrame = stand
		end
		task.wait(0.3)
	end
	task.wait(0.4)
	line(string.format("stand pos=%.1f,%.1f,%.1f seam=%.0f,%.0f,%.0f", root.Position.X, root.Position.Y, root.Position.Z, seam.Position.X, seam.Position.Y, seam.Position.Z))
	state("start")

	local mine = 0
	for i = 1, 40 do
		local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if not hr then
			line("t=" .. string.format("%.1f", i * 0.4) .. " no character")
			break
		end
		local aim = ((seam.Position + Vector3.new(0, 0.5, 0)) - hr.Position).Unit
		hr.CFrame = CFrame.lookAt(hr.Position, hr.Position + aim)
		local ok = Mining.strike(player, aim)
		if ok then
			mine += 1
		end
		task.wait(0.4)
		local p = profile()
		local shards = W.balance(player, "shards")
		line(string.format("swing %d ok=%s pos=%.1f,%.1f,%.1f %s cores=%d", i, tostring(ok), hr.Position.X, hr.Position.Y, hr.Position.Z, W.summary(player), p and p.cores and #p.cores or 0))
		if shards >= 10 and (p and p.cores and #p.cores or 0) >= 1 then
			break
		end
	end
	state("after mining")

	local cores, metBefore = state("before cut")
	local okCut, cutLine = false, "not tried"
	if cores > 0 then
		okCut, cutLine = Cutting.cut(player)
	end
	line(string.format("cut ok=%s line=%s", tostring(okCut), tostring(cutLine)))
	state("after cut")

	-- walk to Sable Vane's plinth and stand on it
	local spot = nil
	if mod then
		for _, f in ipairs(mod.finds()) do
			if f.id == "sable" then
				spot = f
				break
			end
		end
	end
	if spot then
		local want = CFrame.new(spot.pos + Vector3.new(0, 4, 0))
		for attempt = 1, 12 do
			local hr2 = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			if hr2 and (hr2.Position - want.Position).Magnitude < 4 then
				break
			end
			if hr2 then
				hr2.CFrame = want
			end
			task.wait(0.3)
		end
		for i = 1, 8 do
			task.wait(0.5)
			local hr3 = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			local h = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
			local met = mod and metCount(mod, player) or 0
			line(string.format("walk t=%.1f pos=%s dist=%.1f met=%d %s", i * 0.5,
				hr3 and string.format("%.1f,%.1f,%.1f", hr3.Position.X, hr3.Position.Y, hr3.Position.Z) or "nil",
				hr3 and (hr3.Position - spot.pos).Magnitude or -1, met, W.summary(player)))
		end
	end
	state("end")
	return "loop done"
end

return Probe
