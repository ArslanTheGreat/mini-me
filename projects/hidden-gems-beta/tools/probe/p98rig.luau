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

-- Pass 98: one probe run on the fall rig alone. The only height that counts is the one read from the character
-- while it stands. Ground is checked with an overlap column, never a ray.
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

local function solidUnder(cf)
	local parts = workspace:GetPartBoundsInBox(CFrame.new(cf.Position.X, cf.Position.Y - 9, cf.Position.Z),
		Vector3.new(2.5, 20, 2.5), op())
	return #parts > 0
end

local rig = workspace:FindFirstChild('HG_FallRig')
if not rig then
	return 'no rig in the place'
end
local n = 0
for _, d in ipairs(rig:GetChildren()) do
	if d:IsA('BasePart') then
		n += 1
	end
end
table.insert(out, string.format('rig at %s: %d parts', tostring(rig:FindFirstChild('SlabWest') and 'HG_FallRig'), n))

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

-- pad, and where to walk to: off the rim, into the middle gap, off a corner
local WALKS = {
	{ name = 'pad 1, off the north rim', pad = 'Pad1', target = Vector3.new(5992, 400, 5980) },
	{ name = 'pad 2, into the middle gap', pad = 'Pad2', target = Vector3.new(6006, 400, 6000) },
	{ name = 'pad 3, off the east corner', pad = 'Pad3', target = Vector3.new(6020, 400, 6020) },
}

for i, w in ipairs(WALKS) do
	local pad = rig:FindFirstChild(w.pad)
	if not pad then
		table.insert(out, w.name .. ': pad missing')
	else
		local _c, h, r = waitChar()
		local stoodOn = nil
		for attempt = 1, 8 do
			r.CFrame = CFrame.new(pad.Position.X, pad.Position.Y + 4, pad.Position.Z)
			r.AssemblyLinearVelocity = Vector3.zero
			task.wait(0.8)
			local rr = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
			if rr and h.FloorMaterial ~= Enum.Material.Air then
				stoodOn = rr.Position.Y
				break
			end
		end
		if not stoodOn then
			table.insert(out, w.name .. ': never stood on the pad')
		else
			local before = count()
			h:MoveTo(w.target)
			local saved = false
			local low = stoodOn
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
			-- where is he now, and is there a solid column under him
			task.wait(0.6)
			local rr = p.Character.HumanoidRootPart
			local solid = solidUnder(rr.CFrame)
			local landY = rr.Position.Y
			local lowAfter = 1e9
			for _ = 1, 40 do
				task.wait(0.25)
				local r2 = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
				if r2 then
					lowAfter = math.min(lowAfter, r2.Position.Y)
				end
			end
			table.insert(out, string.format(
				'%s: ground under root at %.1f  walked to %.0f,%.0f  fell=%s (low %.1f)  save=%s  %d -> %d  landed %.1f,%.1f,%.1f solid_under=%s  after 10 s = %d  low_after=%.1f',
				w.name, stoodOn, w.target.X, w.target.Z, tostring(low < stoodOn - 10), low, tostring(saved),
				before, after, rr.Position.X, landY, rr.Position.Z, tostring(solid), count(), lowAfter))
		end
	end
end
table.insert(out, string.format('COUNT = %d', count()))
return table.concat(out, '\n')
