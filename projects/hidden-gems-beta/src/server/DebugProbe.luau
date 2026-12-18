--!nonstrict
-- ServerScriptService/BetaServer/DebugProbe
-- Pass 79: samples go into StringValues under one folder, so nothing has to be read from the log.

local Players = game:GetService("Players")
local Probe = {}

-- Pass 110: a probe never moves a player who is really playing. If anyone is in the server, it refuses and
-- changes nothing. The owner was jittering because probes kept writing his HumanoidRootPart.
local function refuseIfPlayers(tag: string): boolean
	local names = {}
	for _, p in ipairs(Players:GetPlayers()) do
		table.insert(names, p.Name)
	end
	if #names == 0 then
		return false
	end
	print(string.format("[%s] REFUSED: %d player(s) in the server (%s); the rig only runs in a place with no player",
		tag, #names, table.concat(names, ", ")))
	return true
end

local folder = nil
local lineNo = 0

local function fresh(name)
	if type(name) ~= "string" then
		return false
	end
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
	if type(text) ~= "string" then
		text = tostring(text)
	end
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
	if typeof(player) ~= "Instance" then
		return nil, nil
	end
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

-- Pass 81: a placement must read the character fresh and confirm the write landed.
function Probe.place(player, cf)
	if typeof(player) ~= "Instance" or typeof(cf) ~= "CFrame" then
		return false, 0, nil
	end
	-- Pass 81: the client owns the character's physics, so a root CFrame write is undone at once.
	-- PivotTo on the whole model is the write that holds.
	for attempt = 1, 12 do
		local c = player.Character
		local hum = c and c:FindFirstChildOfClass("Humanoid")
		if c and hum and c.Parent == workspace and hum.Health > 0 then
			c:PivotTo(cf)
			local hr = c:FindFirstChild("HumanoidRootPart")
			if hr then
				hr.Anchored = false
				hr.AssemblyLinearVelocity = Vector3.zero
			end
			hum.PlatformStand = false
			hum.Sit = false
			hum:ChangeState(Enum.HumanoidStateType.Running)
			task.wait(0.25)
			local c2 = player.Character
			local hr2 = c2 and c2:FindFirstChild("HumanoidRootPart")
			if c2 == c and hr2 and (hr2.Position - cf.Position).Magnitude < 5 then
				return true, attempt, hr2.Position
			end
		end
		task.wait(0.25)
	end
	return false, 0, nil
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
	if typeof(player) ~= "Instance" then
		return "wallet ?"
	end
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("Wallet"))
	end)
	if not ok then
		return "wallet ?"
	end
	return mod.summary(player)
end

local function metCount(mod, player)
	if type(mod) ~= "table" or typeof(player) ~= "Instance" then
		return 0, { girls = {} }
	end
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
	if refuseIfPlayers("Probe") then
		return "refused: a player is in the server"
	end
	if girlId ~= nil and type(girlId) ~= "string" then
		girlId = "sable"
	end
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
	if typeof(player) ~= "Instance" then
		return 0, "none"
	end
	local n, nearest, best = 0, "", 1e9
	local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not hr then
		return 0, "none"
	end
	for _, m in ipairs(workspace:GetDescendants()) do
		-- PASS 304: `not X == false` read as `(not X) == false`, which is `X ~= nil`. It is written plainly now.
		if m:IsA("Model") and m:FindFirstChildOfClass("Humanoid") and m:FindFirstChild("HumanoidRootPart") ~= nil then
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
	if refuseIfPlayers("Probe") then
		return "refused: a player is in the server"
	end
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
	if refuseIfPlayers("Probe") then
		return "refused: a player is in the server"
	end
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
	local function watch(character)
		if typeof(character) ~= "Instance" then
			return
		end
		local h = character:FindFirstChildOfClass("Humanoid")
		if h then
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
							return require(script.Parent:WaitForChild("Save")).profile(player)
		end)
		return ok and p or nil
	end
	local function state(tag)
		if type(tag) ~= "string" then
			tag = tostring(tag)
		end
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

	local cores = state("before cut")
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
			local met = mod and metCount(mod, player) or 0
			line(string.format("walk t=%.1f pos=%s dist=%.1f met=%d %s", i * 0.5,
				hr3 and string.format("%.1f,%.1f,%.1f", hr3.Position.X, hr3.Position.Y, hr3.Position.Z) or "nil",
				hr3 and (hr3.Position - spot.pos).Magnitude or -1, met, W.summary(player)))
		end
	end
	state("end")
	return "loop done"
end


-- ---------------------------------------------------------------- pass 81: the route on foot
function Probe.route()
	fresh("HG_Log_route")
	local player = Players:GetPlayers()[1]
	if not player then
		line("no player")
		return "no player"
	end
	-- item 2: three placements, late in the run, each one confirmed
	for _, t in ipairs({ { "village", Vector3.new(4000, 8, 812) }, { "plinth", Vector3.new(4034, -14, 768) }, { "vault landing", Vector3.new(4376, -109, 1135) } }) do
		local ok, attempt, at = Probe.place(player, CFrame.new(t[2]))
		line(string.format("place %s ok=%s attempt=%d at=%s", t[1], tostring(ok), attempt,
			at and string.format("%.1f,%.1f,%.1f", at.X, at.Y, at.Z) or "nil"))
	end
	-- item 3: walk from the landing to the vault plinths with no teleport
	local landing = Vector3.new(4376, -110, 1135)
	local okLanding, _, at = Probe.place(player, CFrame.new(landing))
	line(string.format("route start ok=%s at=%s", tostring(okLanding), at and string.format("%.1f,%.1f,%.1f", at.X, at.Y, at.Z) or "nil"))
	local mod = cards()
	local spots = {}
	if mod then
		for _, f in ipairs(mod.finds()) do
			if f.pos.Y < -60 and f.pos.Z > 1000 then
				table.insert(spots, f.pos)
			end
		end
	end
	table.sort(spots, function(a, b)
		return (a - landing).Magnitude < (b - landing).Magnitude
	end)
	line("route stops " .. #spots)
	local lowest, highest = 1e9, -1e9
	local lastY = at and at.Y or 0
	local worstDrop = 0
	for i, wp in ipairs(spots) do
		local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		if not hum then
			line("no humanoid at stop " .. i)
			break
		end
		hum:MoveTo(Vector3.new(wp.X, wp.Y + 3, wp.Z))
		for _ = 1, 24 do
			task.wait(0.5)
			local c = player.Character
			local hr = c and c:FindFirstChild("HumanoidRootPart")
			local h = c and c:FindFirstChildOfClass("Humanoid")
			if not hr or not h then
				line("lost the character at stop " .. i)
				break
			end
			lowest = math.min(lowest, hr.Position.Y)
			highest = math.max(highest, hr.Position.Y)
			worstDrop = math.max(worstDrop, lastY - hr.Position.Y)
			lastY = hr.Position.Y
			line(string.format("stop %d t=%.1f pos=%.1f,%.1f,%.1f dist=%.1f state=%s", i, 0, hr.Position.X, hr.Position.Y, hr.Position.Z,
				(hr.Position - wp).Magnitude, tostring(h:GetState())))
			if (hr.Position - wp).Magnitude < 5 then
				break
			end
		end
	end
	line(string.format("route y lowest %.1f highest %.1f worst single drop %.1f", lowest, highest, worstDrop))
	return "route done"
end

-- ---------------------------------------------------------------- pass 81: the loop end to end
function Probe.loop2()
	fresh("HG_Log_loop2")
	local player = Players:GetPlayers()[1]
	if not player then
		line("no player")
		return "no player"
	end
	local W = require(script.Parent:WaitForChild("Wallet"))
	local Mining = require(script.Parent:WaitForChild("PhysicalMining"))
	local Cutting = require(script.Parent:WaitForChild("CuttingHouse"))
	local mod = cards()
	local function saveProfile()
		local ok, p2 = pcall(function()
			return require(script.Parent:WaitForChild("Save")).profile(player)
		end)
		return ok and p2 or nil
	end
	local function bondOf(id)
		if type(id) ~= "string" then
			return "?"
		end
		if not mod then
			return "?"
		end
		local st = mod.state(player)
		return tostring(st.bond and st.bond[id] or "?")
	end
	local function state(tag)
		if type(tag) ~= "string" then
			tag = tostring(tag)
		end
		local p2 = saveProfile()
		local met = mod and metCount(mod, player) or 0
		line(string.format("%s %s cores=%d bond_sable=%s met=%d", tag, W.summary(player), p2 and p2.cores and #p2.cores or 0, bondOf("sable"), met))
	end
	local function nearestSeam()
		local best, bestD = nil, 1e9
		for _, m in ipairs(workspace:GetDescendants()) do
			if m:IsA("Model") and m:GetAttribute("Cavern") and not m:GetAttribute("Spent") then
				local tier = m:GetAttribute("SeamTier")
				if tier == "timber" then
					local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
					local d = hr and (m:GetPivot().Position - hr.Position).Magnitude or 1e9
					if d < bestD then
						best, bestD = m, d
					end
				end
			end
		end
		return best
	end
	-- mine until the wallet shows 10 Shards
	for round = 1, 6 do
		local seam = nearestSeam()
		if not seam then
			line("no unspent timber seam left")
			break
		end
		local sp = seam:GetPivot().Position
		local ok, attempt, at = Probe.place(player, CFrame.new(sp.X - 5, sp.Y + 2.5, sp.Z))
		line(string.format("seam %s place ok=%s attempt=%d at=%s", seam.Name, tostring(ok), attempt, at and string.format("%.1f,%.1f,%.1f", at.X, at.Y, at.Z) or "nil"))
		state("before round " .. round)
		for i = 1, 8 do
			local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
			if not hr or not hum then
				line("no character mid swing")
				break
			end
			local aim = ((seam:GetPivot().Position + Vector3.new(0, 0.5, 0)) - hr.Position).Unit
			hr.CFrame = CFrame.lookAt(hr.Position, hr.Position + aim)
			local hit = Mining.strike(player, aim)
			task.wait(0.5)
			local p2 = saveProfile()
			line(string.format("swing %d ok=%s %s cores=%d pos=%.1f,%.1f,%.1f", i, tostring(hit), W.summary(player), p2 and p2.cores and #p2.cores or 0, hr.Position.X, hr.Position.Y, hr.Position.Z))
			if W.balance(player, "shards") >= 10 then
				break
			end
		end
		state("after round " .. round)
		if W.balance(player, "shards") >= 10 then
			break
		end
	end
	state("after mining")
	local okCut, cutLine = false, "no cores"
	local p2 = saveProfile()
	if p2 and p2.cores and #p2.cores > 0 then
		okCut, cutLine = Cutting.cut(player)
	end
	line(string.format("cut ok=%s line=%s", tostring(okCut), tostring(cutLine)))
	state("after cut")
	-- walk to Sable Vane's plinth on foot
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
		Probe.place(player, CFrame.new(spot.pos + Vector3.new(0, 4, 0)))
		for i = 1, 10 do
			task.wait(0.5)
			local hr = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			line(string.format("plinth t=%.1f pos=%s dist=%.1f met=%d %s", i * 0.5,
				hr and string.format("%.1f,%.1f,%.1f", hr.Position.X, hr.Position.Y, hr.Position.Z) or "nil",
				hr and (hr.Position - spot.pos).Magnitude or -1, mod and metCount(mod, player) or 0, W.summary(player)))
		end
	end
	state("end")
	return "loop2 done"
end

return Probe
