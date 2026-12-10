--!strict
-- Readability pass for the existing diegetic signs. The server already builds the gate,
-- garage, descent and dock boards; this module adds only a thin zone-coloured outline and
-- a slow pulse so the text stays readable at a distance and against a bright sky.
--
-- It never creates a sign and never changes sign text. Client-local cosmetics only.

local Lighting = game:GetService("Lighting")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Showcase = require(Shared:WaitForChild("Showcase"))

local SignGlow = {}

local started = false
local strokes: { [UIStroke]: boolean } = {}
local connection: RBXScriptConnection? = nil
local added: RBXScriptConnection? = nil
local pulseAccumulator = 0
local zoneConnection: RBXScriptConnection? = nil
local MAX_STROKES = 90

local function rgb(values: { number }): Color3
	return Color3.fromRGB(values[1], values[2], values[3])
end

local function accent(): Color3
	local key = Lighting:GetAttribute("ShowcaseZone")
	return rgb(Showcase.zone(if type(key) == "string" then key else "neutral").accent)
end

local function outline(label: TextLabel): ()
	if #strokes >= MAX_STROKES or label:FindFirstChild("ShowcaseStroke") then
		return
	end
	local stroke = Instance.new("UIStroke")
	stroke.Name = "ShowcaseStroke"
	stroke.Color = accent()
	stroke.Thickness = 1.5
	stroke.Transparency = 0.35
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	stroke.Parent = label
	strokes[stroke] = true
end

local function dress(gui: BillboardGui): ()
	for _, child in gui:GetDescendants() do
		if child:IsA("TextLabel") then
			outline(child)
		end
	end
end

local function scan(): ()
	for _, item in workspace:GetDescendants() do
		if item:IsA("BillboardGui") then
			dress(item)
		end
	end
end

function SignGlow.start(): ()
	if started then
		return
	end
	started = true
	scan()
	connection = RunService.Heartbeat:Connect(function(delta)
		pulseAccumulator += delta
		if pulseAccumulator < 0.12 then
			return
		end
		pulseAccumulator = 0
		local color = accent()
		for stroke in strokes do
			if stroke.Parent and stroke.Parent.Parent then
				stroke.Color = color
				stroke.Transparency = 0.32 + math.sin(os.clock() * 1.6) * 0.08
			else
				strokes[stroke] = nil
			end
		end
	end)
	-- A gate that streams in later gets the same treatment on its first billboard.
	added = workspace.DescendantAdded:Connect(function(item)
		if item:IsA("BillboardGui") then
			task.defer(function()
				if item.Parent then
					dress(item)
				end
			end)
		end
	end)
	zoneConnection = Lighting:GetAttributeChangedSignal("ShowcaseZone"):Connect(function()
		local color = accent()
		for stroke in strokes do
			if stroke.Parent then
				stroke.Color = color
			end
		end
	end)
end

function SignGlow.stop(): ()
	started = false
	if connection then
		connection:Disconnect()
		connection = nil
	end
	if added then
		added:Disconnect()
		added = nil
	end
	if zoneConnection then
		zoneConnection:Disconnect()
		zoneConnection = nil
	end
	for stroke in strokes do
		if stroke.Parent then
			stroke:Destroy()
		end
	end
	strokes = {}
end

return SignGlow
