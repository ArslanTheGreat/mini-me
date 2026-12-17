-- HG_ClearBlockers
-- Runs once at start. Clears the rail posts and rail end stubs that the Great
-- Tree Route generator puts inside the walkway at the foot of the timber
-- workings stair. All other rail posts are left as they are.

local POINTS = { Vector2.new(4155.5, 786), Vector2.new(4164.5, 786) }
local TOLERANCE = 0.6
local Y_MIN, Y_MAX = 33, 40
local MAX_TRY = 120
local QUIET_STOP = 10

local cleared = 0
local quiet = 0
local seenRoute = false

for attempt = 1, MAX_TRY do
	local route = workspace:FindFirstChild("HG_TreeRoute")
	local found = 0
	if route then
		seenRoute = true
		for _, part in ipairs(route:GetDescendants()) do
			if part:IsA("BasePart")
				and (part.Name == "Rail post" or part.Name == "Handrail")
				and part.Position.Y > Y_MIN and part.Position.Y < Y_MAX
				and part.Size.X <= 0.5 and part.Size.Z <= 0.5
			then
				local flat = Vector2.new(part.Position.X, part.Position.Z)
				for _, point in ipairs(POINTS) do
					if (flat - point).Magnitude < TOLERANCE then
						print(string.format(
							"HG_ClearBlockers: cleared %s %s at %.2f, %.2f, %.2f",
							part.Name, tostring(part.Size),
							part.Position.X, part.Position.Y, part.Position.Z))
						part:Destroy()
						cleared = cleared + 1
						found = found + 1
						break
					end
				end
			end
		end
	end
	if seenRoute and found == 0 then
		quiet = quiet + 1
		if quiet >= QUIET_STOP then
			break
		end
	else
		quiet = 0
	end
	task.wait(1)
end

if not seenRoute then
	warn("HG_ClearBlockers: HG_TreeRoute did not build, nothing cleared")
	return
end

print("HG_ClearBlockers: walkway to the timber workings stair clear, parts removed = " .. cleared)
