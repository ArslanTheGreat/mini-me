local lion = workspace:FindFirstChild("Mundane_Lion", true)
if not lion then return "no lion" end
local out = { "lion=" .. lion:GetFullName() }
local hum = lion:FindFirstChildOfClass("Humanoid")
table.insert(out, "humanoid=" .. tostring(hum and hum.RigType) .. " primary=" .. tostring(lion.PrimaryPart))
local anchored, free, joints = {}, {}, {}
for _, d in ipairs(lion:GetDescendants()) do
	if d:IsA("BasePart") then
		if d.Anchored then table.insert(anchored, d.Name) else table.insert(free, d.Name) end
	elseif d:IsA("JointInstance") or d.ClassName == "AnimationConstraint" or d:IsA("BaseConstraint") then
		table.insert(joints, d.Name .. ":" .. d.ClassName .. ":en" .. tostring(d.Enabled))
	end
end
table.insert(out, string.format("parts=%d anchored=%d free=%d", #anchored + #free, #anchored, #free))
table.insert(out, "anchored: " .. table.concat(anchored, ","))
table.insert(out, "free: " .. table.concat(free, ","))
table.insert(out, "joints: " .. table.concat(joints, " "))
local root = lion:FindFirstChild("HumanoidRootPart") or lion.PrimaryPart
if root then
	local before = lion:GetPivot()
	local _d = lion:FindFirstChild("HumanoidRootPart")
	table.insert(out, string.format("root=%s anchored=%s pos=%.2f,%.2f,%.2f", root.Name, tostring(root.Anchored), root.Position.X, root.Position.Y, root.Position.Z))
	-- try moving the whole model
	lion:PivotTo(before * CFrame.new(0, 0, 3))
	task.wait(0.4)
	local after = lion:GetPivot()
	table.insert(out, string.format("PivotTo +3 studs: pivot moved %.2f", (after.Position - before.Position).Magnitude))
	lion:PivotTo(before)
end
return table.concat(out, "\n")
