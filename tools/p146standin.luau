-- Pass 146: the sand skitter stand-in, placed before the 20 s re-collect, then waited for.
local CreatureLife = require(game:GetService("ServerScriptService").BetaServer.CreatureLife)
local out = {}
local function say(s)
	table.insert(out, s)
end
local existing = workspace:FindFirstChild("SandSkitter_stand_in")
if not existing then
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("HG_Kind") == "CaveCrab" then
			local clone = d:Clone()
			clone.Name = "SandSkitter_stand_in"
			clone:SetAttribute("Kind", "sand skitter")
			clone:SetAttribute("HG_Kind", nil)
			local _, size = clone:GetBoundingBox()
			clone:PivotTo(CFrame.new(4038, 3 + size.Y / 2, 828))
			clone.Parent = workspace
			local _, rowName = CreatureLife.kindOf(clone)
			say("stand-in from " .. d.Name .. ", kindOf says " .. tostring(rowName))
			break
		end
	end
end
for i = 1, 40 do
	local found = nil
	for _, m in ipairs(workspace:GetDescendants()) do
		if m:IsA("Model") and m.Name == "SandSkitter_stand_in" then
			found = m
		end
	end
	if not found then
		say("stand-in gone at " .. i .. " s")
		break
	end
	local kind = found:GetAttribute("HG_Kind")
	if kind then
		say(string.format("adopted at %d s: HG_Kind=%s range=%s area=%s", i, tostring(kind),
			tostring(found:GetAttribute("HG_Range")), tostring(found:GetAttribute("HG_Area"))))
		break
	end
	task.wait(1)
end
return table.concat(out, "\n")
