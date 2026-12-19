local TweenService = game:GetService("TweenService")
local folder = workspace:WaitForChild("HG_HollowLanterns_Detail", 30)
if folder then
	for _, model in ipairs(folder:GetChildren()) do
		if model:IsA("Model") and model:GetAttribute("Sway") == true then
			local root = model:FindFirstChild("SwayRoot")
			if root and root:IsA("BasePart") then
				task.spawn(function()
					local base = root.CFrame
					local a = base * CFrame.Angles(math.rad(0.5), 0, math.rad(0.28))
					local b = base * CFrame.Angles(math.rad(-0.45), 0, math.rad(-0.25))
					local info = TweenInfo.new(7, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)
					while root.Parent do
						local ok1 = pcall(function()
							TweenService:Create(root, info, { CFrame = a }):Play()
						end)
						if not ok1 or not root.Parent then break end
						task.wait(7)
						if not root.Parent then break end
						local ok2 = pcall(function()
							TweenService:Create(root, info, { CFrame = b }):Play()
						end)
						if not ok2 or not root.Parent then break end
						task.wait(7)
					end
				end)
			end
		end
	end
end
