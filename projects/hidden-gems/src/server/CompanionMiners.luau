--!strict
-- Server-owned live companion miners. The deck leader is summoned into the world, follows
-- with a clamped lag, and takes one slow server hit at a nearby seam. It cannot create a
-- reward: Boot's strike callback uses the same damage_vein/award_deposit path as a player
-- swing, and the companion's hit is capped below the player's own output.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local Characters = require(script.Parent:WaitForChild("Characters"))

export type Leader = {
	id: string,
	name: string,
	color: { number },
	element: string,
}

export type Context = {
	get_leader: (player: Player) -> Leader?,
	find_vein: (player: Player, from: Vector3, range: number) -> any?,
	strike: (player: Player, vein: any) -> (),
	notify: (player: Player, message: string) -> (),
	-- The crew pickaxe model, so the summoned Mica holds the same tool as the crew.
	pickaxe: Model?,
}

type Companion = {
	model: Model,
	root: BasePart,
	leader: Leader,
	lastStrike: number,
	bob: number,
}

local CompanionMiners = {}
local companions: { [Player]: Companion } = {}
local context: Context? = nil

local function build_model(leader: Leader, pickaxe: Model?): (Model, BasePart)
	-- The deck leader is Mica, so the companion is the real Mica crew rig. A block body
	-- read as a second, wrong character in the live capture.
	local model, root = Characters.build_companion({ pickaxe = pickaxe })
	model.Name = "CompanionMiner_" .. leader.id
	root:SetAttribute("CompanionFor", leader.id)
	return model, root
end

-- One pass only, on arrival. The ring opens, the beam fades and ten shards gather
-- at the chest. It never loops and it writes no gameplay state.
local function play_summon(root: Model, color: Color3): ()
	local at = root:GetPivot().Position
	local folder = Instance.new("Folder")
	folder.Name = "CompanionSummonFX"
	folder.Parent = workspace

	local ring = Instance.new("Part")
	ring.Name = "SummonRing"
	ring.Shape = Enum.PartType.Cylinder
	ring.Size = Vector3.new(0.16, 2.60, 2.60)
	ring.CFrame = CFrame.new(at + Vector3.new(0, 0.50, 0)) * CFrame.Angles(0, 0, math.rad(90))
	ring.Color = color
	ring.Material = Enum.Material.Neon
	ring.Transparency = 0.15
	ring.Anchored = true
	ring.CanCollide = false
	ring.CanQuery = false
	ring.CanTouch = false
	ring.Parent = folder

	local beam = Instance.new("Part")
	beam.Name = "SummonBeam"
	beam.Size = Vector3.new(1.60, 8.00, 1.60)
	beam.CFrame = CFrame.new(at + Vector3.new(0, 4.0, 0))
	beam.Color = color
	beam.Material = Enum.Material.Neon
	beam.Transparency = 0.55
	beam.Anchored = true
	beam.CanCollide = false
	beam.CanQuery = false
	beam.CanTouch = false
	beam.Parent = folder

	local shards: { Part } = {}
	for index = 1, 10 do
		local angle = (index - 1) * math.pi / 5
		local shard = Instance.new("Part")
		shard.Name = "SummonShard" .. index
		shard.Size = Vector3.new(0.12, 0.40, 0.12)
		shard.CFrame = CFrame.new(at + Vector3.new(math.cos(angle) * 3.2, 0.8 + (index % 3) * 0.7, math.sin(angle) * 3.2))
			* CFrame.Angles(math.rad(index * 11), math.rad(angle), math.rad(index * 7))
		shard.Color = color
		shard.Material = Enum.Material.Neon
		shard.Anchored = true
		shard.CanCollide = false
		shard.CanQuery = false
		shard.CanTouch = false
		shard.Parent = folder
		table.insert(shards, shard)
	end

	local info = TweenInfo.new(0.9, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
	TweenService:Create(ring, info, { Size = Vector3.new(0.16, 3.6, 3.6), Transparency = 1 }):Play()
	TweenService:Create(beam, info, { Transparency = 1 }):Play()
	for _, shard in shards do
		TweenService:Create(shard, info, {
			CFrame = CFrame.new(at + Vector3.new(0, 2.85, 0)),
			Transparency = 1,
		}):Play()
	end
	task.delay(1.15, function()
		folder:Destroy()
	end)
end

local function remove(player: Player): ()
	local companion = companions[player]
	if companion then
		companion.model:Destroy()
		companions[player] = nil
	end
	player:SetAttribute("CompanionActive", false)
end

function CompanionMiners.summon(player: Player): boolean
	local ctx = context
	if not ctx then
		return false
	end
	local leader = ctx.get_leader(player)
	if not leader then
		return false
	end
	remove(player)
	local model, root = build_model(leader, ctx.pickaxe)
	local character = player.Character
	local base = character and character:FindFirstChild("HumanoidRootPart")
	local look = if base and base:IsA("BasePart") then base.CFrame.LookVector else Vector3.new(0, 0, -1)
	local right = if base and base:IsA("BasePart") then base.CFrame.RightVector else Vector3.new(1, 0, 0)
	local foot = character and (character:FindFirstChild("LeftFoot") or character:FindFirstChild("Left Leg"))
	local groundY = if foot and foot:IsA("BasePart") then foot.Position.Y - foot.Size.Y / 2 elseif base and base:IsA("BasePart") then base.Position.Y - 2.5 else 0
	-- Arrive behind-right, on the ground. The spawn camera sits in front of the face, so
	-- a forward or side spawn would fill the screen; the effect plays around the player.
	local position = if base and base:IsA("BasePart")
		then Vector3.new(base.Position.X - look.X * 5 + right.X * 3, groundY + 1.2, base.Position.Z - look.Z * 5 + right.Z * 3)
		else Vector3.new(0, 1.2, 0)
	model:PivotTo(CFrame.new(position))
	model.Parent = workspace:FindFirstChild("HiddenGemsWorld") or workspace
	if character then
		play_summon(character, Color3.fromRGB(leader.color[1], leader.color[2], leader.color[3]))
	end
	companions[player] = { model = model, root = root, leader = leader, lastStrike = 0, bob = 0 }
	player:SetAttribute("CompanionActive", true)
	player:SetAttribute("CompanionName", leader.name)
	player:SetAttribute("CompanionElement", leader.element)
	ctx.notify(player, string.format("%s joined your dive", leader.name))
	return true
end

function CompanionMiners.dismiss(player: Player): ()
	local ctx = context
	remove(player)
	if ctx then
		ctx.notify(player, "Companion recalled")
	end
end

function CompanionMiners.remove(player: Player): ()
	remove(player)
end

function CompanionMiners.start(ctx: Context): ()
	context = ctx
	Players.PlayerRemoving:Connect(remove)
	if not RunService:IsRunning() then
		return
	end
	task.spawn(function()
		while true do
			task.wait(0.2)
			local now = os.clock()
			for player, companion in pairs(companions) do
				local character = player.Character
				local root = character and character:FindFirstChild("HumanoidRootPart")
				if not character or not root or not root:IsA("BasePart") or not companion.model.Parent then
					if not player.Parent then
						remove(player)
					end
					continue
				end
				-- Follow behind-right at a short lag. The camera sits in front of the face at
				-- spawn, so a forward or side follower would fill the screen. The clamp keeps
				-- a respawn or a teleport from dragging the companion through the world.
				local foot = character:FindFirstChild("LeftFoot") or character:FindFirstChild("Left Leg")
				local groundY = if foot and foot:IsA("BasePart") then foot.Position.Y - foot.Size.Y / 2 else root.Position.Y - 2.5
				local target = Vector3.new(
					root.Position.X - root.CFrame.LookVector.X * 5 + root.CFrame.RightVector.X * 3,
					groundY + 1.2,
					root.Position.Z - root.CFrame.LookVector.Z * 5 + root.CFrame.RightVector.Z * 3
				)
				local current = companion.root.Position
				local delta = target - current
				companion.bob += 0.15
				if delta.Magnitude > 16 then
					companion.model:PivotTo(CFrame.new(target))
				elseif delta.Magnitude > 0.05 then
					local nextPosition = current + delta.Unit * math.min(delta.Magnitude, 0.6)
					nextPosition += Vector3.new(0, math.sin(companion.bob) * 0.14, 0)
					companion.model:PivotTo(CFrame.new(nextPosition))
				else
					companion.model:PivotTo(CFrame.new(current + Vector3.new(0, math.sin(companion.bob) * 0.14, 0)))
				end
				-- Auto-mine only when the player is genuinely nearby and the companion's
				-- own cadence has elapsed. Boot's callback revalidates the seam state.
				if now - companion.lastStrike > 3.2 and ctx then
					local seam = ctx.find_vein(player, companion.root.Position, 28)
					if seam then
						companion.lastStrike = now
						ctx.strike(player, seam)
					end
				end
			end
		end
	end)
end

return CompanionMiners
