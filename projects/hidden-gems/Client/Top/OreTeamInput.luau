local input = game:GetService("UserInputService")
local team = game.ReplicatedStorage:WaitForChild("OreTeam")
local reach = require(game.ReplicatedStorage.Shared.Config).economy.oreReach
local player = game.Players.LocalPlayer

local function selectAt(pos)
	local camera = workspace.CurrentCamera
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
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
	if not processed and state==Enum.UserInputState.Begin then selectAt(points[1]) end
end)
input.InputBegan:Connect(function(key,processed)
	if not processed and key.KeyCode==Enum.KeyCode.G then selectAt(input:GetMouseLocation()) end
end)