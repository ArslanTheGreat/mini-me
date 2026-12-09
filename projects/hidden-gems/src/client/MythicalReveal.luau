--!strict
-- Short camera orbit when the server raises MythicalReveal. The server owns the sighting
-- and the reward; this module only moves the local camera for 2.2 seconds and restores it.
-- Reduced motion skips the orbit entirely.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local MythicalReveal = {}
local connection: RBXScriptConnection? = nil

local function play(): ()
	if GuiService.ReducedMotionEnabled then
		return
	end
	local modelName = player:GetAttribute("MythicalModel")
	local model = if type(modelName) == "string" then workspace:FindFirstChild(modelName, true) else nil
	local root = if model and model:IsA("Model") then model.PrimaryPart or model:FindFirstChildWhichIsA("BasePart") else nil
	if not root then
		return
	end
	local camera = workspace.CurrentCamera
	local previousType = camera.CameraType
	local previousCFrame = camera.CFrame
	camera.CameraType = Enum.CameraType.Scriptable
	local center = root.Position
	local started = os.clock()
	local duration = 2.2
	local render = RunService.RenderStepped:Connect(function()
		local t = math.clamp((os.clock() - started) / duration, 0, 1)
		local angle = math.rad(35 + t * 220)
		local radius = 26 - t * 8
		camera.CFrame = CFrame.lookAt(
			center + Vector3.new(math.cos(angle) * radius, 8 + t * 4, math.sin(angle) * radius),
			center
		)
	end)
	task.delay(duration, function()
		render:Disconnect()
		camera.CameraType = previousType
		camera.CFrame = previousCFrame
	end)
end

function MythicalReveal.start(): ()
	if connection then
		return
	end
	connection = player:GetAttributeChangedSignal("MythicalReveal"):Connect(play)
end

function MythicalReveal.stop(): ()
	if connection then
		connection:Disconnect()
		connection = nil
	end
end

return MythicalReveal
