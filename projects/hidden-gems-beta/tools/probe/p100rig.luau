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

-- Pass 100: the stand check waits for the character to settle (Y stops changing for half a second), then walks.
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

local rig = workspace:FindFirstChild('HG_FallRig')
if not rig then
	return 'no rig'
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

-- settled means: Y has not changed by more than 0.05 studs for 0.5 seconds
local function settle(timeout)
	local quiet = 0
	local last = nil
	local started = os.clock()
	while os.clock() - started < timeout do
		local rr = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
		if rr then
			if last and math.abs(rr.Position.Y - last) < 0.05 then
				quiet += 0.1
				if quiet >= 0.5 then
					return rr.Position.Y
				end
			else
				quiet = 0
			end
			last = rr.Position.Y
		end
		task.wait(0.1)
	end
	return nil
end

local WALKS = {
	{ 'pad 1', 'Pad1', Vector3.new(5992, 400, 5980), 'off the north rim' },
	{ 'pad 2', 'Pad2', Vector3.new(6006, 400, 6000), 'into the middle gap' },
	{ 'pad 3', 'Pad3', Vector3.new(6020, 400, 6020), 'off the east corner' },
}

for i, w in ipairs(WALKS) do
	local pad = rig:FindFirstChild(w[2])
	if not pad then
		table.insert(out, w[1] .. ': pad missing')
	else
		local _c, h, r = waitChar()
		local settled = nil
		for attempt = 1, 3 do
			r.CFrame = CFrame.new(pad.Position.X, pad.Position.Y + 6, pad.Position.Z)
			r.AssemblyLinearVelocity = Vector3.zero
			settled = settle(5)
			if settled then
				break
			end
		end
		if not settled then
			table.insert(out, w[1] .. ': never settled')
		else
			local before = count()
			h:MoveTo(w[3])
			local saved = false
			local low = settled
			for _ = 1, 32 do
				local rr = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
				if rr then
					low = math.min(low, rr.Position.Y)
				end
				if count() > before then
					saved = true
					break
				end
				task.wait(0.25)
			end
			local after = count()
			task.wait(0.6)
			local rr = p.Character.HumanoidRootPart
			local landedY = rr.Position.Y
			local lowAfter = 1e9
			for _ = 1, 40 do
				task.wait(0.25)
				local r2 = p.Character and p.Character:FindFirstChild('HumanoidRootPart')
				if r2 then
					lowAfter = math.min(lowAfter, r2.Position.Y)
				end
			end
			local repeatSave = count() > after
			table.insert(out, string.format(
				'%s %s: settled at y=%.1f  walked %s  save=%s  %d -> %d  lowest=%.1f  landed y=%.1f  after 10 s = %d  repeat=%s  low_after=%.1f',
				w[1], w[4], settled, w[4], tostring(saved), before, after, low, landedY, count(), tostring(repeatSave), lowAfter))
		end
	end
end
local n = count()
table.insert(out, string.format('COUNT = %d', n))
table.insert(out, 'is n 3? ' .. (if n == 3 then 'yes' else 'no'))
return table.concat(out, '\n')
