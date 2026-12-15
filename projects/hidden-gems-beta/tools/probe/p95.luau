-- Pass 95 step 1: find real voids by casting 400 studs straight down and keeping only points that hit nothing.
local ps = game:GetService('Players'):GetPlayers()
local _p = ps[1]
local names = {}
for _, x in ipairs(ps) do
	table.insert(names, x.Name .. '(' .. x.UserId .. ')')
end
local out = { string.format('players=%d [%s] test account', #ps, table.concat(names, ',')) }

local function voidAt(x, y, z)
	local hit = workspace:Raycast(Vector3.new(x, y, z), Vector3.new(0, -400, 0))
	return hit
end

local named = {}
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA('BasePart') then
		local n = string.lower(d.Name)
		if string.find(n, 'shaft') or string.find(n, 'chasm') or string.find(n, 'pit floor') then
			table.insert(named, string.format('%s at %.0f,%.0f,%.0f', d:GetFullName(), d.Position.X, d.Position.Y, d.Position.Z))
			if #named >= 10 then
				break
			end
		end
	end
end
table.insert(out, 'shapes with a void in the name: ' .. #named)
for _, l in ipairs(named) do
	table.insert(out, '  ' .. l)
end

local hits = 0
local nulls = {}
for x = 3800, 4500, 40 do
	for z = 300, 1250, 40 do
		local h = voidAt(x, 60, z)
		if h then
			hits = hits + 1
		else
			table.insert(nulls, { x = x, y = 60, z = z })
		end
	end
end
table.insert(out, string.format('from y=60 down 400: %d points hit ground, %d hit NOTHING', hits, #nulls))
for i = 1, math.min(12, #nulls) do
	local c = nulls[i]
	table.insert(out, string.format('  void candidate %d: %.0f,%.0f,%.0f', i, c.x, c.y, c.z))
end

local NAMED = {
	{ 'pit rim over the cavern', 4319, 60, 909 },
	{ 'mouth of the deep well', 4080, 40, 700 },
	{ 'edge of the vault platform', 4376, 40, 1135 },
	{ 'top of the cavern shaft', 4345, 40, 930 },
	{ 'centre of the big pit floor', 4400, 60, 1050 },
}
for _, c in ipairs(NAMED) do
	local h = voidAt(c[2], c[3], c[4])
	local what = 'NOTHING (real void)'
	if h then
		what = string.format('HIT %s at y=%.1f', h.Instance:GetFullName(), h.Position.Y)
	end
	table.insert(out, string.format('%s (%.0f,%.0f,%.0f): %s', c[1], c[2], c[3], c[4], what))
end

return table.concat(out, '\n')
