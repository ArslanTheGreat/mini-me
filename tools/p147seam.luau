-- Pass 147 proof: the closest a creature body comes to a seam, over the seam-dense stretch (the mine),
-- and how many frames it held instead of moving.
local out = {}
local function say(s)
	table.insert(out, s)
end
local function herd()
	local list = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("HG_Kind") then
			table.insert(list, d)
		end
	end
	return list
end

for _ = 1, 60 do
	if #herd() > 0 then
		break
	end
	task.wait(0.5)
end

local seams = 0
for _, d in ipairs(workspace:GetDescendants()) do
	if d:GetAttribute("SeamTier") then
		seams += 1
	end
end
say("bodies: " .. #herd() .. ", seams with SeamTier: " .. seams)

local closest, closestWho, closestStep = 999, "", ""
local held, samples, moved = 0, 0, 0
local kinds = {}
for _ = 1, 120 do
	for _, m in ipairs(herd()) do
		samples += 1
		local gap = m:GetAttribute("HG_Clear")
		local how = tostring(m:GetAttribute("HG_Step"))
		if type(gap) == "number" then
			if gap < closest then
				closest, closestWho, closestStep = gap, m.Name, how
			end
			if how ~= "hold" then
				moved += 1
				kinds[how] = (kinds[how] or 0) + 1
			end
		end
		held = m:GetAttribute("HG_Held") or 0
		table.insert(out, "") -- keep the list short: nothing per sample
	end
	task.wait(0.1)
end
for i = #out, 1, -1 do
	if out[i] == "" then
		table.remove(out, i)
	end
end
local parts = {}
for kind, count in pairs(kinds) do
	table.insert(parts, kind .. " " .. count)
end
table.sort(parts)
say(string.format("closest body to a seam over 12 s: %.3f studs (%s, step %s); rule 4.00",
	closest, closestWho, closestStep))
say(string.format("frames held by any one body at the end: %d; frames that moved: %d of %d",
	held, moved, samples))
say("moves by kind: " .. table.concat(parts, ", "))
return table.concat(out, "\n")
