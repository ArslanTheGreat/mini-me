--!strict
-- Client half of the Manta's altitude control. It only reads the local seat and
-- sends a -1..1 request; VehicleBay validates the driver and writes the velocity.
-- Keyboard, gamepad and touch buttons share the same request path.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local found = ReplicatedStorage:WaitForChild("HiddenGemsVehicleInput", 10)
local VehicleControls = {}

function VehicleControls.start()
	-- Kept as a no-op so Main.client can call start unconditionally even if the
	-- RemoteEvent never arrives (for example during a very slow asset load).
end

if not found or not found:IsA("RemoteEvent") then
	return VehicleControls
end
local remote: RemoteEvent = found

local CLIMB_KEYS: { [Enum.KeyCode]: number } = {
	[Enum.KeyCode.Space] = 1,
	[Enum.KeyCode.ButtonY] = 1,
	[Enum.KeyCode.LeftShift] = -1,
	[Enum.KeyCode.ButtonB] = -1,
}
local held: { [Enum.KeyCode]: boolean } = {}
local started = false
local nextSend = 0

local playerGui = player:WaitForChild("PlayerGui")
local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsFlightControls"
gui.ResetOnSpawn = false
gui.DisplayOrder = 25
gui.Enabled = false
gui.Parent = playerGui

local function make_button(title: string, position: UDim2, color: Color3): TextButton
	local button = Instance.new("TextButton")
	button.Name = "Flight" .. title
	button.AnchorPoint = Vector2.new(1, 1)
	button.Position = position
	button.Size = UDim2.fromOffset(112, 54)
	button.BackgroundColor3 = Color3.fromRGB(12, 16, 24)
	button.BackgroundTransparency = 0.18
	button.BorderSizePixel = 0
	button.Text = title
	button.TextColor3 = color
	button.TextSize = 15
	button.Font = Enum.Font.GothamBold
	button.AutoButtonColor = false
	button.ZIndex = 30
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = button
	local stroke = Instance.new("UIStroke")
	stroke.Color = color
	stroke.Transparency = 0.35
	stroke.Thickness = 1.4
	stroke.Parent = button
	button.Parent = gui
	return button
end

local upButton = make_button("▲ CLIMB", UDim2.new(1, -18, 1, -82), Color3.fromRGB(255, 214, 110))
local downButton = make_button("▼ DIVE", UDim2.new(1, -18, 1, -18), Color3.fromRGB(90, 224, 235))

local function drive_seat(): VehicleSeat?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local seat = humanoid and humanoid.SeatPart
	if seat and seat:IsA("VehicleSeat") and seat.Name == "DriveSeat" then
		return seat
	end
	return nil
end

local function is_sky_seat(seat: VehicleSeat?): boolean
	local model = seat and seat.Parent
	return model ~= nil and model:GetAttribute("VehicleId") == "sky"
end

local function update()
	local seat = drive_seat()
	if not is_sky_seat(seat) then
		-- Leaving the Manta while a key or touch is held must not arm the next seat.
		if next(held) ~= nil then
			table.clear(held)
		end
		gui.Enabled = false
		return
	end
	gui.Enabled = true
	local value = 0
	for code, direction in CLIMB_KEYS do
		if held[code] then
			value += direction
		end
	end
	value = math.clamp(value, -1, 1)
	local now = os.clock()
	if now < nextSend then
		return
	end
	nextSend = now + 0.1
	remote:FireServer(value)
end

local function set_held(code: Enum.KeyCode, pressed: boolean)
	if CLIMB_KEYS[code] == nil then
		return
	end
	held[code] = pressed
	update()
end

local function bind_button(button: TextButton, code: Enum.KeyCode)
	button.InputBegan:Connect(function(input: InputObject)
		if input.UserInputType == Enum.UserInputType.Touch or input.UserInputType == Enum.UserInputType.MouseButton1 then
			set_held(code, true)
		end
	end)
	button.InputEnded:Connect(function(input: InputObject)
		if input.UserInputType == Enum.UserInputType.Touch or input.UserInputType == Enum.UserInputType.MouseButton1 then
			set_held(code, false)
		end
	end)
end

bind_button(upButton, Enum.KeyCode.Space)
bind_button(downButton, Enum.KeyCode.LeftShift)

function VehicleControls.start()
	if started then
		return
	end
	started = true
	UserInputService.InputBegan:Connect(function(input: InputObject, gameProcessed: boolean)
		if not gameProcessed then
			set_held(input.KeyCode, true)
		end
	end)
	UserInputService.InputEnded:Connect(function(input: InputObject)
		if input.UserInputType == Enum.UserInputType.Touch or input.UserInputType == Enum.UserInputType.MouseButton1 then
			-- A finger can slide off a touch button without its InputEnded firing.
			table.clear(held)
		else
			set_held(input.KeyCode, false)
		end
	end)
	UserInputService.WindowFocusReleased:Connect(function()
		table.clear(held)
		update()
	end)
	RunService.Heartbeat:Connect(update)
end

return VehicleControls
