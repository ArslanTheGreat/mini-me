--!strict
-- Client-side nameplates for the server-owned Gem Muse girls. The server owns the body
-- and the follow loop; the plate is presentation, so each client builds its own and it
-- always faces that camera. The server-created BillboardGui did not render in the live
-- captures, so the plate lives here.

local Workspace = game:GetService("Workspace")

local MuseNameplates = {}
local seen: { [Model]: boolean } = {}
local connection: RBXScriptConnection? = nil

local function add(model: Model): ()
	if seen[model] then
		return
	end
	local head = model:FindFirstChild("Head")
	if not head or not head:IsA("BasePart") then
		return
	end
	seen[model] = true
	local id = model:GetAttribute("MuseId")
	local rank = model:GetAttribute("MuseRank")
	local plate = Instance.new("BillboardGui")
	plate.Name = "MuseNameplate"
	plate.Size = UDim2.fromOffset(220, 54)
	plate.StudsOffset = Vector3.new(0, 1.15, 0)
	plate.AlwaysOnTop = true
	plate.MaxDistance = 60
	plate.Parent = head
	local backing = Instance.new("Frame")
	backing.Size = UDim2.fromScale(1, 1)
	backing.BackgroundColor3 = Color3.fromRGB(8, 14, 22)
	backing.BackgroundTransparency = 0.2
	backing.BorderSizePixel = 0
	backing.Parent = plate
	local nameLabel = Instance.new("TextLabel")
	nameLabel.BackgroundTransparency = 1
	nameLabel.Size = UDim2.new(1, 0, 0.6, 0)
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.Text = string.upper(if typeof(id) == "string" and id ~= "" then id else "MUSE")
	nameLabel.TextColor3 = Color3.fromRGB(120, 238, 218)
	nameLabel.TextSize = 16
	nameLabel.TextStrokeTransparency = 0.2
	nameLabel.Parent = plate
	local rankLabel = Instance.new("TextLabel")
	rankLabel.BackgroundTransparency = 1
	rankLabel.Position = UDim2.new(0, 0, 0.58, 0)
	rankLabel.Size = UDim2.new(1, 0, 0.4, 0)
	rankLabel.Font = Enum.Font.Gotham
	rankLabel.Text = string.format("MUSE · RANK %d", if typeof(rank) == "number" then rank else 1)
	rankLabel.TextColor3 = Color3.fromRGB(224, 236, 244)
	rankLabel.TextSize = 10
	rankLabel.TextStrokeTransparency = 0.4
	rankLabel.Parent = plate
end

function MuseNameplates.start(): ()
	if connection then
		return
	end
	for _, item in Workspace:GetDescendants() do
		if item:IsA("Model") and item.Name == "GemMuseSummon" then
			add(item)
		end
	end
	connection = Workspace.DescendantAdded:Connect(function(item)
		if item:IsA("Model") and item.Name == "GemMuseSummon" then
			add(item)
		end
	end)
end

function MuseNameplates.stop(): ()
	if connection then
		connection:Disconnect()
		connection = nil
	end
end

return MuseNameplates
