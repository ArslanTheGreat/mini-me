--!nonstrict
-- ServerScriptService/BetaServer/CreatureShells
-- Pass 69: every creature gets a head part with a pivot at the neck, driven by a HeadTurn Motor6D.
-- Crest, eyes and antennae move onto it, so a turn carries them.

local Shells = {}
local Players = game:GetService("Players")

-- PASS 229: A NAME MATCH MUST NEVER REACH A PLAYER. `start()` walks every descendant of Workspace for a model
-- called CaveBat, GlowMoth, RockBeetle or Mundane_Lion, and `Mundane_Lion` is also the test player's username, so
-- the player's own character was collected here and rebuilt as a creature shell - Body, neck motor, Head welded on -
-- which is why the player joined a model with a Humanoid, Body Colors and a health script and no limbs at all.
-- The engine's ownership check is the guard: a model that a player owns is not a creature, whatever it is called.
-- Pass 3 round 6: comparing player.Name with model.Name also skipped the real town lion model `Mundane_Lion`
-- whenever the owner/test account `Mundane_Lion` was in the server. Ownership is model identity only.
local function ownedByPlayer(model): boolean
	if typeof(model) ~= "Instance" then
		return false
	end
	if Players:GetPlayerFromCharacter(model) then
		return true
	end
	local hum = model:FindFirstChildOfClass("Humanoid")
	if hum and hum.Player then
		return true
	end
	for _, player in ipairs(Players:GetPlayers()) do
		if player.Character == model then
			return true
		end
	end
	return false
end

local function firstPart(model, names)
	if typeof(model) ~= "Instance" or type(names) ~= "table" then
		return nil
	end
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
	if typeof(model) ~= "Instance" or typeof(size) ~= "Vector3" then
		return nil
	end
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
	neck.CastShadow = false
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
		if m:IsA("Model") and wanted[m.Name] and not ownedByPlayer(m) then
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
