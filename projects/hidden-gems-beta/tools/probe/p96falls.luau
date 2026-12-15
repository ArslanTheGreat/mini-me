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

-- Pass 96 step 1 and 3: three real falls by walking off an edge, then the misfire checks.
-- Ground is always tested with an overlap column, never a ray.
local ps = game:GetService('Players'):GetPlayers()
local p = ps[1]
local names = {}
for _, x in ipairs(ps) do
	table.insert(names, x.Name .. '(' .. x.UserId .. ')')
end
local ctl = game:GetService('ServerStorage'):FindFirstChild('FallControl')
local out = { string.format('players=%d [%s] test account', #ps, table.concat(names, ',')) }

local function count()
	return tonumber(ctl:Invoke('Count', p)) or -1
end

local function op()
	local o = OverlapParams.new()
	o.FilterType = Enum.RaycastFilterType.Exclude
	o.FilterDescendantsInstances = { p.Character }
	o.RespectCanCollide = true
	return o
end

local function solidColumn(x, z)
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, 20, z), Vector3.new(2.5, 60, 2.5), op())
	return #parts > 0
end

-- stand height: highest collidable top under 60 at that cell
local function standY(x, z)
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, 20, z), Vector3.new(2.5, 60, 2.5), op())
	local best = nil
	for _, q in ipairs(parts) do
		local top = q.Position.Y + q.Size.Y * 0.5
		if top <= 30 then
			if not best or top > best then
				best = top
			end
		end
	end
	return best
end

local groundY = {}
local voids = {}
for x = 3700, 4500, 16 do
	for z = 400, 1300, 16 do
		if solidColumn(x, z) then
			groundY[x .. ',' .. z] = standY(x, z) or 0
		else
			table.insert(voids, { x = x, z = z })
		end
	end
end
local pairsFound = {}
for _, v in ipairs(voids) do
	for _, d in ipairs({ { 8, 0 }, { -8, 0 }, { 0, 8 }, { 0, -8 } }) do
		local gx, gz = v.x + d[1], v.z + d[2]
		local gy = groundY[gx .. ',' .. gz]
		if gy and gy > -5 then
			table.insert(pairsFound, { gx = gx, gz = gz, gy = gy, vx = v.x, vz = v.z })
			break
		end
	end
end
table.insert(out, string.format('ground cells with a real void next to them, at town level: %d', #pairsFound))

local picks = {}
for _, c in ipairs(pairsFound) do
	local ok = true
	for _, q in ipairs(picks) do
		if (Vector2.new(c.gx, c.gz) - Vector2.new(q.gx, q.gz)).Magnitude < 80 then
			ok = false
			break
		end
	end
	if ok and (Vector2.new(c.gx, c.gz) - Vector2.new(3700, 1122)).Magnitude > 80 then
		table.insert(picks, c)
		if #picks >= 3 then
			break
		end
	end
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

for i, pk in ipairs(picks) do
	local _c, h, r = waitChar()
	r.CFrame = CFrame.new(pk.gx, pk.gy + 4, pk.gz)
	r.AssemblyLinearVelocity = Vector3.zero
	task.wait(2.0)
	local before = count()
	-- walk off the edge: no position is written into the air, the humanoid walks and physics does the rest
	h:MoveTo(Vector3.new(pk.vx, pk.gy + 2, pk.vz))
	local saved = false
	for _ = 1, 24 do
		task.wait(0.25)
		if count() > before then
			saved = true
			break
		end
	end
	local after = count()
	local lowY = 1e9
	for _ = 1, 40 do
		task.wait(0.25)
		local rr = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
		if rr then
			lowY = math.min(lowY, rr.Position.Y)
		end
	end
	table.insert(out, string.format(
		'fall %d: stood %.0f,%.1f,%.0f  walked to the void at %.0f,%.0f  save fired=%s  saves %d -> %d  after 10 s standing=%d  low_y=%.1f',
		i, pk.gx, pk.gy, pk.gz, pk.vx, pk.vz, tostring(saved), before, after, count(), lowY))
end
table.insert(out, string.format('COUNT AFTER THREE FALLS = %d', count()))

-- misfire: plaza jump
local _c, h, r = waitChar()
local py = solidColumn(4019, 800) and (standY(4019, 800) or 4) or 4
r.CFrame = CFrame.new(4019, py + 4, 800)
r.AssemblyLinearVelocity = Vector3.zero
task.wait(1.8)
local m1 = count()
h.Jump = true
task.wait(2.6)
table.insert(out, string.format('misfire plaza jump: %d -> %d', m1, count()))

-- misfire: the Great Tree climb platform, found by its own name
local platform = nil
for _, d in ipairs(workspace:GetDescendants()) do
	local n = string.lower(d.Name)
	if d:IsA('BasePart') and (string.find(n, 'climb') or string.find(n, 'great tree') or string.find(n, 'greattree')) then
		platform = d
		break
	end
end
if platform then
	local topY = platform.Position.Y + platform.Size.Y * 0.5
	r.CFrame = CFrame.new(platform.Position.X, topY + 5, platform.Position.Z)
	r.AssemblyLinearVelocity = Vector3.zero
	task.wait(2.2)
	local t1 = count()
	h.Jump = true
	task.wait(2.4)
	table.insert(out, string.format('misfire %s at %.0f,%.1f,%.0f: %d -> %d', platform.Name, platform.Position.X, topY, platform.Position.Z, t1, count()))
else
	table.insert(out, 'no part named climb or great tree found')
end

table.insert(out, "ramps: not tested this run (time)")
table.insert(out, string.format('FINAL COUNT = %d', count()))
return table.concat(out, '\n')
