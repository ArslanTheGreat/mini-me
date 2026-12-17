--!nonstrict
-- ServerScriptService/BetaServer/CastRigs
-- Pass 68: real rigs for the nine townsfolk. Each gets a tool welded to a hand and a WorkShoulder
-- Motor6D from the torso to the tool, so the client can swing it in a slow loop. The body stays still.

local CastRigs = {}

local M = Enum.Material
local C = {
	timber = Color3.fromRGB(122, 90, 60),
	timberDark = Color3.fromRGB(96, 70, 48),
	iron = Color3.fromRGB(96, 90, 86),
	cloth = Color3.fromRGB(150, 128, 96),
	net = Color3.fromRGB(120, 104, 78),
	paper = Color3.fromRGB(226, 216, 196),
	brass = Color3.fromRGB(160, 126, 68),
	stone = Color3.fromRGB(132, 126, 116),
}

-- who, which hand, what tool, and the loop name
local ROLES = {
	{ key = "smith", hand = "RightHand", tool = "hammer", loop = "hammer swing" },
	{ key = "sitter", hand = "LeftHand", tool = "net", loop = "net mending" },
	{ key = "well_keeper", hand = "LeftHand", tool = "cloth", loop = "cloth wipe" },
	{ key = "shopkeeper", hand = "RightHand", tool = "ledger", loop = "ledger turn" },
	{ key = "sweeper", hand = "RightHand", tool = "broom", loop = "broom sweep" },
	{ key = "queue_one", hand = "RightHand", tool = "basket", loop = "basket hold" },
	{ key = "queue_two", hand = "LeftHand", tool = "spoon", loop = "spoon stir" },
	{ key = "walker_one", hand = "RightHand", tool = "rope", loop = "rope coil" },
	{ key = "walker_two", hand = "LeftHand", tool = "keyring", loop = "key ring" },
}

local folder = nil
local made = 0

local function part(name, size, colour, material)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = colour
	p.Material = material or M.Wood
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Massless = true
	p.Parent = folder
	made += 1
	return p
end

local function buildTool(kind, handCF)
	local tool = nil
	local extras = {}
	if kind == "hammer" then
		tool = part("Hammer head", Vector3.new(0.5, 0.35, 0.35), C.iron, M.Metal)
		table.insert(extras, { part("Hammer haft", Vector3.new(0.12, 1.1, 0.12), C.timber, M.Wood), CFrame.new(0, -0.55, 0) })
	elseif kind == "net" then
		tool = part("Net hoop", Vector3.new(1.1, 1.1, 0.12), C.net, M.Fabric)
		table.insert(extras, { part("Net pole", Vector3.new(0.1, 1.6, 0.1), C.timber, M.Wood), CFrame.new(0, -0.8, 0) })
	elseif kind == "cloth" then
		tool = part("Cloth", Vector3.new(0.7, 0.5, 0.1), C.cloth, M.Fabric)
	elseif kind == "ledger" then
		tool = part("Ledger", Vector3.new(0.6, 0.08, 0.45), C.paper, M.SmoothPlastic)
	elseif kind == "broom" then
		tool = part("Broom head", Vector3.new(0.5, 0.2, 0.7), C.cloth, M.Fabric)
		table.insert(extras, { part("Broom stick", Vector3.new(0.1, 1.5, 0.1), C.timber, M.Wood), CFrame.new(0, -0.75, 0) })
	elseif kind == "basket" then
		tool = part("Basket", Vector3.new(0.8, 0.6, 0.8), C.timber, M.WoodPlanks)
	elseif kind == "spoon" then
		tool = part("Spoon", Vector3.new(0.16, 0.5, 0.1), C.iron, M.Metal)
	elseif kind == "rope" then
		tool = part("Rope coil", Vector3.new(0.5, 0.5, 0.5), C.net, M.Fabric)
		tool.Shape = Enum.PartType.Cylinder
	elseif kind == "keyring" then
		tool = part("Key ring", Vector3.new(0.35, 0.35, 0.08), C.brass, M.Metal)
		tool.Shape = Enum.PartType.Cylinder
	end
	if tool then
		tool.CFrame = handCF
		for _, extra in ipairs(extras) do
			local p, offset = extra[1], extra[2]
			p.CFrame = handCF * offset
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = tool
			weld.Part1 = p
			weld.Parent = p
		end
	end
	return tool
end

local started = false

function CastRigs.start()
	-- Pass 11 round 19: count this build, not the sum of every earlier start.
	-- Pass 11 carry round 19: a second start returns before rebuilding the tools and joints.
	-- Pass 12 round 12: rebuild when the live folder is gone, and do not lock out a late TownFolk.
	if started then
		if folder and folder.Parent then
			return
		end
	end
	local folk = workspace:FindFirstChild("TownFolk")
	if not folk then
		print("[Cast] no TownFolk folder")
		return
	end
	started = true
	made = 0
	local old = workspace:FindFirstChild("HG_CastRigs")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_CastRigs"
	folder.Parent = workspace

	local lines = {}
	for _, role in ipairs(ROLES) do
		local model = nil
		for _, m in ipairs(folk:GetChildren()) do
			if m:IsA("Model") and string.find(string.lower(m.Name), role.key) then
				model = m
				break
			end
		end
		if model then
			local hand = model:FindFirstChild(role.hand) or model:FindFirstChild("RightHand") or model:FindFirstChild("LeftHand")
			local torso = model:FindFirstChild("Torso") or model:FindFirstChild("UpperTorso") or model:FindFirstChild("HumanoidRootPart")
			if hand and torso then
				local tool = buildTool(role.tool, hand.CFrame * CFrame.new(0, -0.4, 0))
				if tool then
					local weld = Instance.new("WeldConstraint")
					weld.Part0 = hand
					weld.Part1 = tool
					weld.Parent = tool
					-- the shoulder: torso to tool, so a transform swings the tool and not the body
					local joint = Instance.new("Motor6D")
					joint.Name = "WorkShoulder"
					joint.Part0 = torso
					joint.Part1 = tool
					joint.C0 = torso.CFrame:ToObjectSpace(hand.CFrame) * CFrame.new(0, -0.4, 0)
					joint.C1 = CFrame.new()
					joint.Parent = torso
					table.insert(lines, string.format("%s: %s, loop %s", model.Name, role.tool, role.loop))
				end
			end
		end
	end
	print(string.format("[Cast] %d rigs built, %d tool parts", #lines, made))
	for _, l in ipairs(lines) do
		print("[Cast] " .. l)
	end
end

return CastRigs
