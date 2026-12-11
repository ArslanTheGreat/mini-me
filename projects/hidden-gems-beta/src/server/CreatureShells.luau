--!nonstrict
-- ServerScriptService/BetaServer/CreatureShells
-- Pass 69: every creature gets a head part with a pivot at the neck, driven by a HeadTurn Motor6D.
-- Crest, eyes and antennae move onto it, so a turn carries them.

local Shells = {}

local function firstPart(model, names)
	for _, n in ipairs(names) do
		local d = model:FindFirstChild(n, true)
		if d and d:IsA("BasePart") then
			return d
		end
	end
	return nil
end

local heads = {}

local function build(model, size)
	local body = firstPart(model, { "Body", "Shell", "Torso", "HumanoidRootPart" })
	local oldHead = firstPart(model, { "Head", "Crest" })
	if not body or not oldHead then
		return nil
	end
	local pivotCF = oldHead.CFrame
	local neck = Instance.new("Part")
	neck.Name = "NeckPivot"
	neck.Size = size
	neck.Transparency = 1
	neck.CanCollide = false
	neck.CanQuery = false
	neck.CanTouch = false
	neck.Massless = true
	neck.Anchored = false
	neck.CFrame = pivotCF
	neck.Parent = model
	local motor = Instance.new("Motor6D")
	motor.Name = "HeadTurn"
	motor.Part0 = body
	motor.Part1 = neck
	motor.C0 = body.CFrame:ToObjectSpace(pivotCF)
	motor.C1 = CFrame.new()
	motor.Parent = body
	local moved = 0
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") and d ~= neck and d ~= body then
			if d.Name == "Head" or d.Name == "Crest" or d.Name == "Eye" or d.Name == "Antenna" then
				local weld = Instance.new("WeldConstraint")
				weld.Part0 = neck
				weld.Part1 = d
				weld.Parent = d
				moved += 1
			end
		end
	end
	table.insert(heads, { model = model.Name, neck = neck })
	return moved
end

function Shells.start()
	heads = {}
	local wanted = { CaveBat = true, GlowMoth = true, RockBeetle = true, Mundane_Lion = true }
	local lines = {}
	for _, m in ipairs(workspace:GetDescendants()) do
		if m:IsA("Model") and wanted[m.Name] then
			local moved = build(m, Vector3.new(0.5, 0.5, 0.5))
			if moved then
				table.insert(lines, string.format("%s (%s): neck pivot, %d parts moved onto it", m.Name, m.Parent and m.Parent.Name or "?", moved))
			else
				table.insert(lines, string.format("%s (%s): no body or head found; children %d, body %s, crest %s",
					m.Name, m.Parent and m.Parent.Name or "?", #m:GetChildren(),
					tostring(m:FindFirstChild("Body")), tostring(m:FindFirstChild("Crest"))))
			end
		end
	end
	print(string.format("[Shells] %d creatures given a neck pivot", #heads))
	for _, l in ipairs(lines) do
		print("[Shells] " .. l)
	end
end

return Shells
