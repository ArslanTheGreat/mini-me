--!nonstrict
-- StarterPlayerScripts/BetaClient/QualityClient
-- Pass 65: a simple quality setting. High is the full rig. Low turns shadows off and halves the lights,
-- so a phone can hold its frames. G switches, and the setting is remembered for the session.

local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local low = false

local function allLights()
	local out = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		local l = d:FindFirstChildWhichIsA("PointLight") or d:FindFirstChildWhichIsA("SpotLight")
		if l then
			table.insert(out, l)
		end
	end
	return out
end

local function setLow(on)
	low = on
	Lighting.GlobalShadows = not on
	Lighting.ShadowSoftness = on and 0 or 0.2
	local lights = allLights()
	for i, l in ipairs(lights) do
		l.Enabled = (not on) or (i % 2 == 0)
	end
	if on then
		-- low also drops the shadow casting on the world, which is the expensive half
		local n = 0
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("BasePart") and d.CastShadow then
				d.CastShadow = false
				n += 1
				if n > 4000 then
					break
				end
			end
		end
	end
	print(string.format("[Quality] %s: global shadows %s, %d of %d lights on, part shadows %s",
		on and "LOW" or "HIGH", tostring(Lighting.GlobalShadows), on and math.floor(#lights / 2) or #lights, #lights,
		on and "off" or "on"))
end

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.G then
		setLow(not low)
	end
end)

-- a small button, bottom left, under the cards button
local gui = player:WaitForChild("PlayerGui"):FindFirstChild("GirlCards")
if gui then
	local b = Instance.new("TextButton")
	b.Name = "Quality button"
	b.AnchorPoint = Vector2.new(0, 1)
	b.Position = UDim2.new(0, 12, 1, -168)
	b.Size = UDim2.new(0, 104, 0, 34)
	b.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	b.BackgroundTransparency = 0.15
	b.Font = Enum.Font.GothamBold
	b.TextSize = 13
	b.TextColor3 = Color3.fromRGB(246, 240, 230)
	b.Text = "QUALITY: HIGH"
	b.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 8)
	c.Parent = b
	local st = Instance.new("UIStroke")
	st.Color = Color3.fromRGB(186, 146, 84)
	st.Thickness = 1.2
	st.Parent = b
	b.Activated:Connect(function()
		setLow(not low)
		b.Text = low and "QUALITY: LOW" or "QUALITY: HIGH"
	end)
end

print("[Quality] ready: G switches high and low. Low turns global shadows off, drops part shadows and halves the lights.")
