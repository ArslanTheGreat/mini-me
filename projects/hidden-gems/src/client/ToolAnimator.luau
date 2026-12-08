--!strict
-- Utility tools share a handle but not a pose. These local Grip tweens distinguish the
-- scanner lift, the charge plunge, the grapple recoil and the flare kick. The server owns
-- the hit and the drill loop; this module only makes the held silhouette readable.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local ToolAnimator = {}

type Bound = {
	base: CFrame,
	loop: RBXScriptConnection?,
	tool: Tool,
}

local bound: { [Tool]: Bound } = {}
local started = false

local POSES: { [string]: CFrame } = {
	scanner = CFrame.Angles(math.rad(-18), 0, math.rad(6)),
	charge = CFrame.Angles(math.rad(24), 0, 0),
	grapple = CFrame.Angles(math.rad(-26), 0, math.rad(-4)),
	flare = CFrame.Angles(math.rad(12), 0, math.rad(5)),
	lantern = CFrame.Angles(math.rad(-7), 0, 0),
}

local function restore(tool: Tool, base: CFrame): ()
	TweenService:Create(tool, TweenInfo.new(0.2, Enum.EasingStyle.Quad), { Grip = base }):Play()
end

local function bind(tool: Tool): ()
	if bound[tool] or tool:GetAttribute("ToolId") == nil then
		return
	end
	local id = tostring(tool:GetAttribute("ToolId"))
	local base = tool.Grip
	local entry: Bound = { base = base, loop = nil, tool = tool }
	bound[tool] = entry

	if id == "drill" then
		entry.loop = RunService.Heartbeat:Connect(function()
			if not tool.Parent then
				return
			end
			if tool:GetAttribute("DrillRunning") == true then
				tool.Grip = base * CFrame.Angles(math.sin(os.clock() * 28) * 0.08, 0, math.cos(os.clock() * 21) * 0.04)
			else
				tool.Grip = base
			end
		end)
	else
		local pose = POSES[id]
		if pose then
			tool.Activated:Connect(function()
				local target = base * pose
				TweenService:Create(tool, TweenInfo.new(0.12, Enum.EasingStyle.Quad), { Grip = target }):Play()
				task.delay(0.18, function()
					if tool.Parent then
						restore(tool, base)
					end
				end)
			end)
		end
	end

	tool.Destroying:Connect(function()
		if entry.loop then
			entry.loop:Disconnect()
			entry.loop = nil
		end
		bound[tool] = nil
	end)
end

local function scan(container: Instance?): ()
	if not container then
		return
	end
	for _, child in container:GetChildren() do
		if child:IsA("Tool") then
			bind(child)
		end
	end
	container.ChildAdded:Connect(function(child)
		if child:IsA("Tool") then
			bind(child)
		end
	end)
end

function ToolAnimator.start()
	if started then
		return
	end
	started = true
	scan(player:FindFirstChildOfClass("Backpack"))
	scan(player.Character)
	player.CharacterAdded:Connect(function(character)
		scan(character)
	end)
	player.ChildAdded:Connect(function(child)
		if child:IsA("Backpack") then
			scan(child)
		end
	end)
end

function ToolAnimator.stop()
	for tool, entry in bound do
		if entry.loop then
			entry.loop:Disconnect()
		end
		if tool.Parent then
			tool.Grip = entry.base
		end
	end
	bound = {}
	started = false
end

return ToolAnimator
