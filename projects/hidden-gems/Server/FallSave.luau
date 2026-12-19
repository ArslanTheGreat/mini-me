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
local prevPos = {}          -- [player] = last frame position, to spot a teleport

local SPOTS = {
	{ "village spawn", Vector3.new(3995, 4, 814) },
	{ "plaza", Vector3.new(4019, 4, 795) },
	{ "cutting bench", Vector3.new(4148, 2, 766) },
	-- Pass 47: the terrace walk, the rope bridge and the far landing now have named safe spots.
	{ "the terrace", Vector3.new(3760, 10, 862) },
	{ "the rope bridge", Vector3.new(3760, 10, 904) },
	{ "the far landing", Vector3.new(3760, 10, 948) },
	-- Pass 47: the great tree climb decks, hollow and lookout now have named safe spots.
	{ "the first tree deck", Vector3.new(4124, 23, 786) },
	{ "the second tree deck", Vector3.new(4141, 23, 786) },
	{ "the bough deck", Vector3.new(4160, 34, 786) },
	{ "the hollow", Vector3.new(4160, 34, 779) },
	{ "the lookout", Vector3.new(4160, 41, 762) },
	{ "timber seam row", Vector3.new(4345, -29, 930) },
	{ "deep well", Vector3.new(4080, 2, 700) },
	{ "the vault", Vector3.new(4354, -113, 1112) },
	{ "cavern rim", Vector3.new(4319, -6, 905) },
	{ "the bridge", Vector3.new(4360, -8, 1000) },
	{ "fall rig", Vector3.new(6000, 400, 6000) },
	{ "Hollow shaft landing", Vector3.new(-12, -24, -460) },
	{ "Hollow deep hall", Vector3.new(-250, -282, -760) },
	{ "Hollow lantern vault", Vector3.new(35, -120, 296) },
	{ "Lost Meridian tide vault", Vector3.new(-22, -28.5, -171) },
	{ "Lost Meridian sunken shrine", Vector3.new(70, -215, -640) },
}

local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude
params.IgnoreWater = true
params.RespectCanCollide = true

-- RULE FOR EVERY LATER SCAN: rays lie about floors. Some floors have CanQuery = false, so a ray passes
-- straight through them while a character stands on them. Ground is checked with an overlap column and
-- RespectCanCollide, never with a ray.
local overlapParams = OverlapParams.new()
overlapParams.FilterType = Enum.RaycastFilterType.Exclude
overlapParams.RespectCanCollide = true

local HEADROOM_BOX = Vector3.new(2.5, 5.6, 2.5)

local function hasHeadroom(topY: number, x: number, z: number, character): boolean
	local p = OverlapParams.new()
	p.FilterType = Enum.RaycastFilterType.Exclude
	p.RespectCanCollide = true
	p.FilterDescendantsInstances = { character }
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, topY + 3.1, z), HEADROOM_BOX, p)
	return #parts == 0
end

local function spotUsable(cf: CFrame, character): boolean
	return hasGround(cf, character) and hasHeadroom(cf.Position.Y - 3.2, cf.Position.X, cf.Position.Z, character)
end

local function inWorldBounds(pos: Vector3): boolean
	return pos.X > 3000 and pos.X < 7000 and pos.Z > 500 and pos.Z < 7000 and pos.Y > FLOOR_MIN and pos.Y < 500
end

local function hasGround(cf: CFrame, character): boolean
	if typeof(cf) ~= "CFrame" or typeof(character) ~= "Instance" then
		return false
	end
	overlapParams.FilterDescendantsInstances = { character }
	-- Pass 18 round 11: check only the floor band under the feet, not rock overhead or deep void.
	local parts = workspace:GetPartBoundsInBox(CFrame.new(cf.Position.X, cf.Position.Y - 3, cf.Position.Z),
		Vector3.new(2.5, 4, 2.5), overlapParams)
	return #parts > 0
end

-- Pass 46: a named spot carries a guessed height, so a spot 2 studs above its floor failed the
-- narrow hasGround band and was skipped as a rescue point. Measure the floor in a tall column and
-- stand the root 3.2 above that measured top.
local function safeCfAt(pos: Vector3, character): CFrame?
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or typeof(character) ~= "Instance" then
		return nil
	end
	overlapParams.FilterDescendantsInstances = { character }
	local parts = workspace:GetPartBoundsInBox(CFrame.new(pos.X, pos.Y, pos.Z), Vector3.new(2.5, 16, 2.5), overlapParams)
	local top = nil
	for _, p in ipairs(parts) do
		if p:IsA("BasePart") and p.CanCollide then
			local up = p.CFrame.UpVector
			local reach = math.abs(up.Y) * p.Size.Y / 2 + math.abs(p.CFrame.RightVector.Y) * p.Size.X / 2 + math.abs(p.CFrame.LookVector.Y) * p.Size.Z / 2
			local at = p.Position.Y + reach
			-- Pass 47: only accept a floor near the spot, not a roof or other collidable part up to 8 studs
			-- overhead, which used to win as the highest part and brought the player onto the roof.
			if at <= pos.Y + 3 and (not top or at > top) then
				top = at
			end
		end
	end
	if not top then
		return nil
	end
	-- Pass 49: a named spot under a roof is not safe. Reject it when head height is blocked.
	if not hasHeadroom(top, pos.X, pos.Z, character) then
		return nil
	end
	return CFrame.new(pos.X, top + 3.2, pos.Z)
end

local function nearestSafeGround(pos: Vector3, character): CFrame?
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or typeof(character) ~= "Instance" then
		return nil
	end
	local best, bestD = nil, 1e9
	for _, spot in ipairs(SPOTS) do
		local cf = safeCfAt(spot[2], character)
		if cf then
			local d = (spot[2] - pos).Magnitude
			if d < bestD then
				best, bestD = cf, d
			end
		end
	end
	return best
end

local function spotName(pos: Vector3): string
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return "unnamed ground"
	end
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
	stuck[player] = nil
	prevPos[player] = nil
end

local rigPoint = Vector3.new(6000, 400, 6000)

local function rescue(player, root, rec, character)
	if typeof(player) ~= "Instance" or typeof(root) ~= "Instance" or type(rec) ~= "table" or typeof(rec.cf) ~= "CFrame" or typeof(character) ~= "Instance" then
		return nil
	end
	local drop = rec.cf.Position.Y - root.Position.Y
	-- Pass 96: the ground we return him to must really be ground. Last pass the save put him on a ledge that
	-- dropped him again. Check with an overlap column, then take the next named ground if it fails.
	if not spotUsable(rec.cf, character) then
		local safe = nearestSafeGround(root.Position, character)
		if not safe then
			safe = safeCfAt(SPOTS[1][2], character)
		end
		if safe then
			print(string.format("[FallSave] %s: the ground at %.0f,%.0f,%.0f has nothing under it, using a named ground",
				player.Name, rec.cf.Position.X, rec.cf.Position.Y, rec.cf.Position.Z))
			rec = { cf = safe, spot = "named ground (checked)" }
		end
	end
	saves[player] = (saves[player] or 0) + 1
	-- Pass 93: if the same rescue happens twice in ten seconds, the remembered ground itself is the problem
	-- (a spawn platform over the village is the case that fired 36 times). Go to the nearest named ground.
	local st = stuck[player]
	if not st or os.clock() - st.at > 10 then
		st = { n = 0, at = os.clock() }
		stuck[player] = st
	end
	st.n += 1
	-- Pass 99: the rig is a test place. It never sends a character to the village.
	local rigDistance = (rigPoint - root.Position).Magnitude
	if st.n >= 2 and rigDistance > 80 and root.Position.Y < 300 then
		-- Pass 12 round 20: keep the old spot name for the log before rec points at the new ground.
		local previousSpot = rec.spot
		local safe = nearestSafeGround(root.Position, character)
		if not safe then
			safe = safeCfAt(SPOTS[1][2], character)
		end
		if safe then
			rec = { cf = safe, spot = "named ground (checked)" }
			print(string.format("[FallSave] stuck at %s, moving %s to safe ground %.0f,%.0f,%.0f", tostring(previousSpot), player.Name, safe.Position.X, safe.Position.Y, safe.Position.Z))
		end
		-- Pass 11 round 9: clear the stuck count even when no safe named ground exists.
		st.n = 0
	end
	player:SetAttribute("HG_SaveAt", os.clock())
	-- the client fades out, we move, the client fades back in: one second in all
	root.AssemblyLinearVelocity = Vector3.zero
	root.AssemblyAngularVelocity = Vector3.zero
	root.CFrame = rec.cf
	last[player] = rec
	print(string.format("[FallSave] save #%d %s spot=%s drop=%.1f studs back to %.0f,%.0f,%.0f",
		saves[player], player.Name, rec.spot, drop, rec.cf.Position.X, rec.cf.Position.Y, rec.cf.Position.Z))
end

local function finitePosition(v: Vector3): boolean
	if typeof(v) ~= "Vector3" then
		return false
	end
	return v.X == v.X and v.Y == v.Y and v.Z == v.Z
		and v.X ~= math.huge and v.X ~= -math.huge
		and v.Y ~= math.huge and v.Y ~= -math.huge
		and v.Z ~= math.huge and v.Z ~= -math.huge
end

local function step()
	local now = os.clock()
	-- PASS 270: THE HARNESS OWNS THE BODY. While `ReplicatedStorage.HG_Drive` is true a still is being taken and
	-- the body is moved by hand, so a rescue must not teleport it. Measured without this gate: six saves in a row,
	-- back to (4080, 5, 700) and into the well at (4000, -37, 586). That teleport loop is the 80 studs of drift
	-- and the body seen flat on the sand, not the bank.
	local drive = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Drive")
	if drive and drive:IsA("BoolValue") and drive.Value then
		return
	end
	for _, player in ipairs(Players:GetPlayers()) do
		local ch = player.Character
		local hum = ch and ch:FindFirstChildOfClass("Humanoid")
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") and hum and hum.Health > 0 then
			local rec = last[player]
			if not finitePosition(root.Position) then
				last[player] = nil
				prevPos[player] = nil
				continue
			end
			local pos = root.Position
			local oldPos = prevPos[player]
			local jump = if oldPos then (pos - oldPos).Magnitude else 0
			prevPos[player] = pos
			-- Pass 99: a single step of more than 60 studs sideways or up is a teleport, not a fall. Forget the
			-- remembered ground and start again from where he now stands, so a test can place a character without
			-- the net pulling him back to the last place he stood.
			if rec then
				local moved = (root.Position - rec.cf.Position).Magnitude
				-- Hollow Lanterns: the Deep Road gate and any straight warp move the player in one frame.
				-- That is a door, not a fall: forget the old ground so the rescue does not pull him back.
				local gateAt = player:GetAttribute("HG_DeepGateAt")
				-- Pass 20 round 7: an infinite gate time is not a fresh gate; only a finite recent time is.
				local byGate = type(gateAt) == "number" and gateAt == gateAt and gateAt ~= math.huge and gateAt ~= -math.huge and gateAt <= now and (now - gateAt) < 2
				local byJump = jump > 45
				if byGate or byJump or (moved > 60 and root.Position.Y > rec.cf.Position.Y - DROP) then
					local how = if byGate then "deep gate" elseif byJump then "teleport" else "move"
					print(string.format("[FallSave] forgot ground after a %s of %.1f studs", how, moved))
					last[player] = nil
					rec = nil
					cool[player] = now
				end
			end
			if rec and root.Position.Y < rec.cf.Position.Y - DROP and now - (cool[player] or 0) > COOLDOWN then
				cool[player] = now
				rescue(player, root, rec, ch)
			elseif now - (cool[player] or 0) > 0.6 and hum.FloorMaterial ~= Enum.Material.Air then
				-- Pass 46: rays lie about CanQuery=false floors. Remember the ground from an overlap
				-- column under the feet, the same way hasGround checks it, and only above the dead line.
				overlapParams.FilterDescendantsInstances = { ch }
				local standing = workspace:GetPartBoundsInBox(CFrame.new(root.Position.X, root.Position.Y - 3, root.Position.Z), Vector3.new(2.5, 4, 2.5), overlapParams)
				local top = nil
				for _, p in ipairs(standing) do
					if p:IsA("BasePart") and p.CanCollide then
						local up = p.CFrame.UpVector
						local reach = math.abs(up.Y) * p.Size.Y / 2 + math.abs(p.CFrame.RightVector.Y) * p.Size.X / 2 + math.abs(p.CFrame.LookVector.Y) * p.Size.Z / 2
						local at = p.Position.Y + reach
						if at > FLOOR_MIN and (root.Position.Y - at) <= 8 and (not top or at > top) then
							top = at
						end
					end
				end
				-- Pass 49: never remember ground off the map (0,0,0 during a save load); only named areas count.
				if top and inWorldBounds(Vector3.new(root.Position.X, top, root.Position.Z)) then
					local spot = spotName(Vector3.new(root.Position.X, top, root.Position.Z))
					last[player] = { cf = CFrame.new(root.Position.X, top + 3.2, root.Position.Z), spot = spot }
				end
			end
		end
	end
end

-- Pass 94: the cause of "I keep falling under the map". A stray SpawnLocation sat at 4019, -116, 409, under
-- the world, and every respawn used it: the character appeared 116 studs below the village and the save put it
-- back, over and over. Any spawn under the map is turned off at boot.
local function spawnUsable(d): boolean
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.RespectCanCollide = true
	local parts = workspace:GetPartBoundsInBox(CFrame.new(d.Position.X, d.Position.Y + 1 - 8, d.Position.Z), Vector3.new(2.5, 16, 2.5), params)
	local top = nil
	for _, part in ipairs(parts) do
		if part:IsA("BasePart") and part.CanCollide then
			local up = part.CFrame.UpVector
			local reach = math.abs(up.Y) * part.Size.Y / 2 + math.abs(part.CFrame.RightVector.Y) * part.Size.X / 2 + math.abs(part.CFrame.LookVector.Y) * part.Size.Z / 2
			local at = part.Position.Y + reach
			if at <= d.Position.Y + 3 and (not top or at > top) then
				top = at
			end
		end
	end
	if not top then
		return false
	end
	local above = workspace:GetPartBoundsInBox(CFrame.new(d.Position.X, top + 3.1, d.Position.Z), HEADROOM_BOX, params)
	return #above == 0
end

local function fixStraySpawns()
	local n = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("SpawnLocation") and d.Enabled then
			-- Pass 49: disable any spawn with no grounded, headroom-clear spot, not only one under y -60.
			local under = d.Position.Y < -60
			if under or not spawnUsable(d) then
				d.Enabled = false
				n += 1
				print(string.format("[Spawn] disabled %s spawn at %.0f,%.0f,%.0f",
					if under then "stray" else "blocked", d.Position.X, d.Position.Y, d.Position.Z))
			end
		end
	end
	print(string.format("[Spawn] stray spawns under the map: %d disabled", n))
end

local started = false

function FallSave.start()
	if started then
		return
	end
	started = true
	fixStraySpawns()
	RunService.Heartbeat:Connect(step)
	local watchConns = {}
	local function watchPlayer(player: Player)
		watchConns[player] = player.CharacterAdded:Connect(function(char)
			task.wait(1)
			if player.Character ~= char then
				return
			end
			last[player] = nil
			cool[player] = nil
			stuck[player] = nil
			prevPos[player] = nil
			-- Pass 49: a join during a save load can land at 0,0,0 or float; put it on the village spawn floor.
			local root = char:FindFirstChild("HumanoidRootPart")
			if root and root:IsA("BasePart") then
				local pos = root.Position
				if finitePosition(pos) and (pos.Magnitude < 1 or not hasGround(CFrame.new(pos.X, pos.Y, pos.Z), char)) then
					local safe = safeCfAt(SPOTS[1][2], char)
					if safe then
						root.AssemblyLinearVelocity = Vector3.zero
						root.AssemblyAngularVelocity = Vector3.zero
						root.CFrame = safe
						player:SetAttribute("HG_SaveAt", os.clock())
						print(string.format("[FallSave] %s spawned off the floor at %.0f,%.0f,%.0f, placed at village spawn",
							player.Name, pos.X, pos.Y, pos.Z))
					end
				end
			end
		end)
	end
	for _, player in ipairs(Players:GetPlayers()) do
		watchPlayer(player)
	end
	Players.PlayerAdded:Connect(watchPlayer)
	Players.PlayerRemoving:Connect(function(player)
		local conn = watchConns[player]
		if conn then
			conn:Disconnect()
		end
		watchConns[player] = nil
		last[player] = nil
		cool[player] = nil
		saves[player] = nil
		stuck[player] = nil
		prevPos[player] = nil
	end)
	local control = game:GetService("ServerStorage"):FindFirstChild("FallControl")
	if not control then
		control = Instance.new("BindableFunction")
		control.Name = "FallControl"
		control.Parent = game:GetService("ServerStorage")
	end
	control.OnInvoke = function(action, player)
		local who = player or Players:GetPlayers()[1]
		if not who then
			if action == "Count" then
				return 0
			end
			return nil
		end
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
