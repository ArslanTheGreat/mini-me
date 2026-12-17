local input = game:GetService("UserInputService")
local team = game.ReplicatedStorage:WaitForChild("OreTeam")
local rawReach = require(game.ReplicatedStorage.Shared.Config).economy.oreReach
-- Pass 20 round 10: a NaN, non-positive or missing oreReach must not poison the ray length.
local function reachStuds(value)
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n <= 0 then
		return 13
	end
	return n
end
local reach = reachStuds(rawReach)
local player = game.Players.LocalPlayer

local function selectAt(pos)
	-- Pass 20 round 10: a missing or malformed touch point must not index nil or make a NaN ray.
	if typeof(pos) ~= "Vector2" then return end
	if pos.X ~= pos.X or pos.Y ~= pos.Y or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge then return end
	local camera = workspace.CurrentCamera
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if root and not root:IsA("BasePart") then root = nil end
	local ores = workspace:FindFirstChild("HG_Ores")
	if not camera or not root or not ores then return end
	local ray = camera:ViewportPointToRay(pos.X,pos.Y)
	local filter = RaycastParams.new()
	filter.FilterType = Enum.RaycastFilterType.Include
	filter.FilterDescendantsInstances = {ores}
	local distance = (camera.CFrame.Position-root.Position).Magnitude + reach
	local hit = workspace:Raycast(ray.Origin,ray.Direction*distance,filter)
	local m = hit and hit.Instance:FindFirstAncestorWhichIsA("Model")
	if m and m:GetAttribute("OreType") then team:FireServer(m) end
end

input.TouchLongPress:Connect(function(points,state,processed)
	if not processed and state==Enum.UserInputState.Begin then selectAt(points and points[1]) end
end)
input.InputBegan:Connect(function(key,processed)
	if not processed and key.KeyCode==Enum.KeyCode.G then selectAt(input:GetMouseLocation()) end
end)