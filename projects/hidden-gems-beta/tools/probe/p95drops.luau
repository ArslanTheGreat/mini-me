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

-- Pass 95 step 2, second try. A ray misses parts with CanQuery = false, and the floor under the rim is one of
-- those: three "voids" I picked by ray turned out to be solid. This test asks for parts in a tall box instead,
-- which sees every collidable part whatever its CanQuery says.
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

local char = p.Character
local op = OverlapParams.new()
op.FilterType = Enum.RaycastFilterType.Exclude
op.FilterDescendantsInstances = { char }
op.RespectCanCollide = true

local function solidAt(x, z)
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, -140, z), Vector3.new(2.5, 400, 2.5), op)
	return #parts > 0
end

local groundY = {}
local voids = {}
for x = 3700, 4600, 8 do
	for z = 250, 1300, 8 do
		if solidAt(x, z) then
			local h = workspace:Raycast(Vector3.new(x, 60, z), Vector3.new(0, -400, 0))
			groundY[x .. ',' .. z] = h and h.Position.Y or 0
		else
			table.insert(voids, { x = x, z = z })
		end
	end
end
local gn = 0
for _ in pairs(groundY) do
	gn = gn + 1
end
table.insert(out, string.format('cells: %d with a collidable part, %d with none (real voids)', gn, #voids))

local pairsFound = {}
for _, v in ipairs(voids) do
	for _, d in ipairs({ { 8, 0 }, { -8, 0 }, { 0, 8 }, { 0, -8 } }) do
		local gx, gz = v.x + d[1], v.z + d[2]
		if groundY[gx .. ',' .. gz] ~= nil then
			table.insert(pairsFound, { gx = gx, gz = gz, gy = groundY[gx .. ',' .. gz], vx = v.x, vz = v.z })
			break
		end
	end
end
table.insert(out, 'ground cells touching a real void: ' .. #pairsFound)

local picks = {}
for _, c in ipairs(pairsFound) do
	local far = true
	for _, q in ipairs(picks) do
		if (Vector2.new(c.gx, c.gz) - Vector2.new(q.gx, q.gz)).Magnitude < 60 then
			far = false
			break
		end
	end
	if far then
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
	local _c, _h, r = waitChar()
	r.CFrame = CFrame.new(pk.gx, pk.gy + 5, pk.gz)
	r.AssemblyLinearVelocity = Vector3.zero
	task.wait(1.8)
	local before = count()
	r.CFrame = CFrame.new(pk.vx, pk.gy + 10, pk.vz)
	r.AssemblyLinearVelocity = Vector3.zero
	task.wait(2.5)
	local after = count()
	local lowY = 1e9
	for _ = 1, 40 do
		task.wait(0.25)
		local rr = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
		if rr then
			lowY = math.min(lowY, rr.Position.Y)
		end
	end
	table.insert(out, string.format('drop %d: stood %.0f,%.1f,%.0f  void %.0f,%.0f  saves %d -> %d  after 10 s = %d  low_y=%.1f',
		i, pk.gx, pk.gy, pk.gz, pk.vx, pk.vz, before, after, count(), lowY))
end
table.insert(out, string.format('DROP TOTAL = %d', count()))

local _c, h, r = waitChar()
local py = (workspace:Raycast(Vector3.new(4019, 120, 800), Vector3.new(0, -200, 0)))
local pyY = py and py.Position.Y or 4
r.CFrame = CFrame.new(4019, pyY + 4, 800)
r.AssemblyLinearVelocity = Vector3.zero
task.wait(1.8)
local m1 = count()
h.Jump = true
task.wait(2.6)
table.insert(out, string.format('misfire plaza jump: %d -> %d', m1, count()))
table.insert(out, string.format('FINAL COUNT = %d', count()))
return table.concat(out, '\n')
