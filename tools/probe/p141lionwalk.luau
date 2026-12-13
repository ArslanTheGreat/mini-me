local lion = workspace:FindFirstChild("Mundane_Lion", true)
local root = lion:FindFirstChild("HumanoidRootPart")
local out = {}
local startWalk = lion:GetAttribute("HG_Walk") or 0
local start = root.Position
local path = 0
local previous = start
local drops = 0
for i = 1, 30 do
	task.wait(0.1)
	local now = root.Position
	local d = (now - previous).Magnitude
	path += d
	if d < 0.02 then drops += 1 end
	previous = now
end
local endWalk = lion:GetAttribute("HG_Walk") or 0
table.insert(out, string.format("lion 3.0 s: net %.2f studs, path %.2f studs, still ticks %d/30, HG_Walk %.2f -> %.2f (delta %.2f)",
	(previous - start).Magnitude, path, drops, startWalk, endWalk, endWalk - startWalk))
table.insert(out, string.format("goal=%.2f fled=%s calls=%s", lion:GetAttribute("HG_Goal") or -1,
	tostring(lion:GetAttribute("HG_Fled")), tostring(lion:GetAttribute("HG_Calls"))))
return table.concat(out, "\n")
