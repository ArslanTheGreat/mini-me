--!nonstrict
-- StarterPlayerScripts/BetaClient/RideClient
-- Pass 169: the RIDE button in the bottom row, and the short camera hold after a buy or a use.
-- The button only asks. ServerScriptService.BetaServer.Ride owns what a ride is and how fast it goes.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local snipe = gui:WaitForChild("SnipeHud", 30)
if not snipe then
	return "RideClient: no SnipeHud"
end

local FieldBag = require(script.Parent.Parent:WaitForChild("FieldBag"))

local button, state, asking = nil, nil, false

local function ask(id)
	local folder = ReplicatedStorage:FindFirstChild("ShopRemotes") or ReplicatedStorage:WaitForChild("ShopRemotes", 8)
	local fn = folder and (folder:FindFirstChild("Ride") or folder:WaitForChild("Ride", 8))
	if not fn then
		return nil
	end
	local ok, answer = pcall(function()
		return fn:InvokeServer(id)
	end)
	if ok and type(answer) == "table" then
		return answer
	end
end

local KNOWN = { skates = true, bike = true, reli_bike = true, hoverboard = true }

local function pick(s)
	if type(s) ~= "table" then return nil end
	if type(s.riding) == "string" and not KNOWN[s.riding] then
		s = { owned = s.owned }
	end
	if type(s.riding) == "string" and s.riding ~= "" then return s.riding end
	if type(s.owned) == "table" then
		local cleanOwned = {}
		for id in pairs(KNOWN) do
			cleanOwned[id] = s.owned[id] == true
		end
		s = { riding = s.riding, owned = cleanOwned }
	end
	local owned = if type(s.owned) == "table" then s.owned else {}
	if owned.hoverboard then return "hoverboard" end
	if owned.reli_bike then return "reli_bike" end
	if owned.bike then return "bike" end
	if owned.skates then return "skates" end
	return nil
end

local function paint()
	if not button then return end
	local tag = button:FindFirstChild("Label")
	if not tag then return end
	local id = pick(state)
	if not id then
		tag.Text = "RIDE"
		tag.TextColor3 = Color3.fromRGB(150, 140, 120)
		return
	end
	if state and type(state.riding) == "string" and KNOWN[state.riding] then
		tag.Text = "STOP"
		tag.TextColor3 = Color3.fromRGB(255, 210, 140)
	elseif id == "skates" then
		tag.Text = "SKATE"
		tag.TextColor3 = Color3.fromRGB(150, 214, 190)
	elseif id == "hoverboard" then
		tag.Text = "BOARD"
		tag.TextColor3 = Color3.fromRGB(214, 168, 96)
	elseif id == "bike" then
		tag.Text = "BIKE"
		tag.TextColor3 = Color3.fromRGB(150, 214, 190)
	elseif id == "reli_bike" then
		tag.Text = "RELI"
		tag.TextColor3 = Color3.fromRGB(150, 214, 190)
	else
		tag.Text = "RIDE"
		tag.TextColor3 = Color3.fromRGB(150, 214, 190)
	end
end

local function refresh()
	state = ask(nil) or state
	paint()
end

-- ---------------------------------------------------------------- the camera hold
-- One short look at the character after a buy or a use, so the player sees the item where it now is.
local function hold()
	local cam = workspace.CurrentCamera
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not (cam and root) then return end
	if cam.CameraType == Enum.CameraType.Scriptable then return end
	local look = root.Position + Vector3.new(0, 1.2, 0)
	local to = CFrame.lookAt(look + root.CFrame.LookVector * -5.5 + Vector3.new(0, 2.2, 0), look)
	cam.CameraType = Enum.CameraType.Scriptable
	TweenService:Create(cam, TweenInfo.new(0.28, Enum.EasingStyle.Quad), { CFrame = to }):Play()
	task.delay(1.2, function()
		if cam.CameraType == Enum.CameraType.Scriptable then
			cam.CameraType = Enum.CameraType.Custom
		end
	end)
end

player:GetAttributeChangedSignal("HG_Focus"):Connect(hold)
player:GetAttributeChangedSignal("HG_Ride"):Connect(refresh)

-- ---------------------------------------------------------------- the button
local function bind()
	button = snipe:FindFirstChild("RIDE", true)
	if not button or not button:IsA("TextButton") then
		return false
	end
	button.Activated:Connect(function()
		local id = pick(state)
		if not id then
			FieldBag.open("Gear")
			if _G.HG_shopTab then
				_G.HG_shopTab("looks")
			end
			print("[Ride] no ride owned yet: LOOKS tab shows skates, bike, reli-bike and the hoverboard")
			return
		end
		if asking then return end
		asking = true
		local answer = ask(id)
		asking = false
		if answer then
			state = answer
			paint()
			print(string.format("[Ride] %s -> %s", id, tostring(answer.line or answer.riding)))
		end
	end)
	refresh()
	return true
end

if not bind() then
	task.spawn(function()
		for _ = 1, 20 do
			task.wait(1)
			if bind() then return end
		end
	end)
end
task.spawn(function()
	while true do
		task.wait(3)
		if button then refresh() end
	end
end)

print("[Ride] client ready: RIDE button in the bottom row, camera hold on a buy")
return "RideClient ready"
