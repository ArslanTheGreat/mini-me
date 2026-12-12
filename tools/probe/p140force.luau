local ch = game.Players.LocalPlayer.Character
local upper = ch:FindFirstChild("RightUpperArm")
local joint = upper:FindFirstChild("RightShoulder")
local base = joint.Transform
local t0 = os.clock()
local conn
conn = game:GetService("RunService").RenderStepped:Connect(function()
	joint.Transform = base * CFrame.Angles(math.rad(-70), 0, 0)
	if os.clock() - t0 > 8 then
		conn:Disconnect()
	end
end)
return "forcing -70 deg for 8 s, base=" .. tostring(base)
