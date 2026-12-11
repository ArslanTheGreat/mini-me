--!nonstrict
-- ServerScriptService/BetaServer/FallSave
-- Pass 92: a player who drops more than 40 studs below the ground he last stood on comes back to that ground.
-- No penalty, no lost cores, a one second fade on the client, and one log line per save.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local FallSave = {}
local DROP = 40            -- studs below the remembered ground
local FLOOR_MIN = -430     -- never remember a ground under the map
local COOLDOWN = 2         -- seconds between two saves for one player
local REACH = 16           -- how far down we look for ground each frame

local last = {}            -- [player] = { cf = CFrame, spot = string }
local saves = {}           -- [player] = number of saves
local cool = {}            -- [player] = os.clock of the last save
local stuck = {}           -- [player] = { n = saves in a row, at = os.clock }

local SPOTS = {
	{ "village spawn", Vector3.new(3995, 4, 814) },
	{ "plaza", Vector3.new(4019, 4, 795) },
	{ "cutting bench", Vector3.new(4148, 2, 766) },
	{ "timber seam row", Vector3.new(4345, -29, 930) },
	{ "deep well", Vector3.new(4080, 2, 700) },
	{ "the vault", Vector3.new(4376, -113, 1135) },
	{ "cavern rim", Vector3.new(4319, -6, 905) },
	{ "the bridge", Vector3.new(4360, -8, 1000) },
}

local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude
params.IgnoreWater = true

local function spotName(pos: Vector3): string
	local best, bestDistance = "unnamed ground", 1e9
	for _, spot in ipairs(SPOTS) do
		local d = (pos - spot[2]).Magnitude
		if d < bestDistance then
			best, bestDistance = spot[1], d
		end
	end
	return best
end

function FallSave.count(player): number
	return saves[player] or 0
end

function FallSave.forget(player)
	last[player] = nil
	cool[player] = nil
	saves[player] = 0
end

local function rescue(player, root, rec)
	local drop = rec.cf.Position.Y - root.Position.Y
	saves[player] = (saves[player] or 0) + 1
	-- Pass 93: if the same rescue happens twice in ten seconds, the remembered ground itself is the problem
	-- (a spawn platform over the village is the case that fired 36 times). Go to the nearest named ground.
	local st = stuck[player]
	if not st or os.clock() - st.at > 10 then
		st = { n = 0, at = os.clock() }
		stuck[player] = st
	end
	st.n += 1
	if st.n >= 2 then
		local best, bestD = nil, 1e9
		for _, spot in ipairs(SPOTS) do
			local d = (spot[2] - root.Position).Magnitude
			if d < bestD then
				best, bestD = spot, d
			end
		end
		if best then
			rec = { cf = CFrame.new(best[2] + Vector3.new(0, 3.2, 0)), spot = best[1] .. " (safe ground)" }
			st.n = 0
			print(string.format("[FallSave] stuck at %s, moving %s to %s", tostring(rec.spot), player.Name, best[1]))
		end
	end
	player:SetAttribute("HG_SaveAt", os.clock())
	-- the client fades out, we move, the client fades back in: one second in all
	root.AssemblyLinearVelocity = Vector3.zero
	root.CFrame = rec.cf
	last[player] = rec
	print(string.format("[FallSave] save #%d %s spot=%s drop=%.1f studs back to %.0f,%.0f,%.0f",
		saves[player], player.Name, rec.spot, drop, rec.cf.Position.X, rec.cf.Position.Y, rec.cf.Position.Z))
end

local function step()
	local now = os.clock()
	for _, player in ipairs(Players:GetPlayers()) do
		local ch = player.Character
		local hum = ch and ch:FindFirstChildOfClass("Humanoid")
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		if root and hum and hum.Health > 0 then
			local rec = last[player]
			if rec and root.Position.Y < rec.cf.Position.Y - DROP and now - (cool[player] or 0) > COOLDOWN then
				cool[player] = now
				rescue(player, root, rec)
			elseif now - (cool[player] or 0) > 0.6 and hum.FloorMaterial ~= Enum.Material.Air then
				-- remember the ground every frame, from a short ray, and only ground above the dead line
				params.FilterDescendantsInstances = { ch }
				local hit = workspace:Raycast(root.Position, Vector3.new(0, -REACH, 0), params)
				-- Pass 93: only ground under a standing foot is ground. A roof passed in mid fall is not,
				-- and remembering one made the save fire 28 times at spawn.
				if hit and hit.Position.Y > FLOOR_MIN and (root.Position.Y - hit.Position.Y) <= 8 then
					local spot = spotName(hit.Position)
					last[player] = { cf = CFrame.new(hit.Position + Vector3.new(0, 3.2, 0)), spot = spot }
				end
			end
		end
	end
end

-- Pass 94: the cause of "I keep falling under the map". A stray SpawnLocation sat at 4019, -116, 409, under
-- the world, and every respawn used it: the character appeared 116 studs below the village and the save put it
-- back, over and over. Any spawn under the map is turned off at boot.
local function fixStraySpawns()
	local n = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("SpawnLocation") and d.Position.Y < -60 and d.Enabled then
			d.Enabled = false
			n += 1
			print(string.format("[Spawn] disabled stray spawn at %.0f,%.0f,%.0f", d.Position.X, d.Position.Y, d.Position.Z))
		end
	end
	print(string.format("[Spawn] stray spawns under the map: %d disabled", n))
end

function FallSave.start()
	fixStraySpawns()
	RunService.Heartbeat:Connect(step)
	Players.PlayerAdded:Connect(function(player)
		player.CharacterAdded:Connect(function()
			task.wait(1)
			last[player] = nil
			cool[player] = nil
		end)
	end)
	Players.PlayerRemoving:Connect(function(player)
		last[player] = nil
		cool[player] = nil
		saves[player] = nil
	end)
	local control = game:GetService("ServerStorage"):FindFirstChild("FallControl")
	if not control then
		control = Instance.new("BindableFunction")
		control.Name = "FallControl"
		control.Parent = game:GetService("ServerStorage")
	end
	control.OnInvoke = function(action, player)
		local who = player or Players:GetPlayers()[1]
		if action == "Count" then
			return FallSave.count(who)
		elseif action == "Forget" then
			FallSave.forget(who)
			return true
		end
		return nil
	end
	print(string.format("[FallSave] ready: drop of %d studs, fade of 1 s, cooldown %d s, %d spot names",
		DROP, COOLDOWN, #SPOTS))
end

return FallSave
