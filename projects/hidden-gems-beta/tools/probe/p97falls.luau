-- Pass 110 guard: a probe never moves a player who is really playing. If anyone is in the server it stops here.
do
	local names = {}
	for _, p in ipairs(game:GetService("Players"):GetPlayers()) do
		table.insert(names, p.Name)
	end
	if #names > 0 then
		print(string.format("[Probe] REFUSED: %d player(s) in the server (%s); the rig only runs in a place with no player",
			#names, table.concat(names, ", ")))
		return
	end
end

-- Pass 97: read the cached pairs, stand on real ground, then walk off the edge.
-- The stored gy is the top of the highest part in the column, which can be a roof, so the stand height is read
-- from the character after it settles. Ground is always tested with an overlap column, never a ray.
local ps = game:GetService('Players'):GetPlayers()
local p = ps[1]
local ctl = game:GetService('ServerStorage'):FindFirstChild('FallControl')
local out = {}

local function count()
	return tonumber(ctl:Invoke('Count', p)) or -1
end

local function waitChar()
	for i = 1, 80 do
		local c = p.Character
		local h = c and c:FindFirstChildOfClass('Humanoid')
		local r = c and c:FindFirstChild('HumanoidRootPart')
		if c and c.Parent == workspace and h and h.Health > 0 and r then
			return c, h, r
		end
		task.wait(0.25)
	return
	end
	return
end

-- three pairs, given as arguments by the driver: gx, gz, gy, vx, vz each
local PICKS = {
	{ 3962, 1128, 12.0, 3962, 1132 },
	{ 4042, 1128, 12.0, 4042, 1132 },
	{ 4138, 1124, 12.0, 4142, 1124 },
}

for i, pk in ipairs(PICKS) do
	local gx, gz, gy, vx, vz = pk[1], pk[2], pk[3], pk[4], pk[5]
	local placed = false
	local _c, h, r = waitChar()
	for attempt = 1, 6 do
		_c, h, r = waitChar()
		r.CFrame = CFrame.new(gx, gy + 4, gz)
		r.AssemblyLinearVelocity = Vector3.zero
		task.wait(1.2)
		local rr = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
		if rr and h.FloorMaterial ~= Enum.Material.Air then
			placed = true
			break
		end
	end
	if not placed then
		table.insert(out, string.format('fall %d: could not stand at %d,%d', i, gx, gz))
	else
		local standY = p.Character.HumanoidRootPart.Position.Y
		local before = count()
		h:MoveTo(Vector3.new(vx, standY - 2, vz))
		local saved = false
		local low = standY
		for _ = 1, 32 do
			task.wait(0.25)
			local rr = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
			if rr then
				low = math.min(low, rr.Position.Y)
			end
			if count() > before then
				saved = true
				break
			end
		end
		local after = count()
		for _ = 1, 40 do
			task.wait(0.25)
		end
		table.insert(out, string.format('fall %d: stood %d,%.1f,%d  void %d,%d  lowest=%.1f  save=%s  %d -> %d  after 10 s = %d',
			i, gx, standY, gz, vx, vz, low, tostring(saved), before, after, count()))
	end
end
table.insert(out, string.format('COUNT = %d', count()))
return table.concat(out, '\n')
