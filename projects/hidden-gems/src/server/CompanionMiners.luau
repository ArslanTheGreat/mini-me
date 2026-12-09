--!strict
-- Server-owned live companion miners. The deck leader is summoned into the world, follows
-- with a clamped lag, and takes one slow server hit at a nearby seam. It cannot create a
-- reward: Boot's strike callback uses the same damage_vein/award_deposit path as a player
-- swing, and the companion's hit is capped below the player's own output.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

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

local function part(parent: Instance, name: string, size: Vector3, position: Vector3, color: Color3, material: Enum.Material): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = position
	item.Color = color
	item.Material = material
	item.Anchored = false
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.Massless = true
	item.Parent = parent
	return item
end

local function weld(parent: Instance, root: BasePart, item: BasePart): ()
	local joint = Instance.new("WeldConstraint")
	joint.Part0 = root
	joint.Part1 = item
	joint.Parent = parent
end

local function build_model(leader: Leader): (Model, BasePart)
	local color = Color3.fromRGB(leader.color[1], leader.color[2], leader.color[3])
	local model = Instance.new("Model")
	model.Name = "CompanionMiner_" .. leader.id
	local root = part(model, "Root", Vector3.new(2.0, 3.0, 1.2), Vector3.zero, color, Enum.Material.SmoothPlastic)
	root.Anchored = true
	model.PrimaryPart = root
	local torso = part(model, "Torso", Vector3.new(2.5, 3.0, 1.5), root.Position, color:Lerp(Color3.new(1, 1, 1), 0.15), Enum.Material.SmoothPlastic)
	local head = part(model, "Head", Vector3.new(1.8, 1.8, 1.8), root.Position + Vector3.new(0, 2.7, 0), Color3.fromRGB(228, 196, 164), Enum.Material.SmoothPlastic)
	local hair = part(model, "Hair", Vector3.new(2.1, 1.0, 2.0), head.Position + Vector3.new(0, 0.9, -0.05), color, Enum.Material.SmoothPlastic)
	local crest = part(model, "Crest", Vector3.new(0.7, 0.7, 0.4), torso.Position + Vector3.new(0, 0.6, 0.95), color, Enum.Material.Neon)
	local aura = part(model, "Aura", Vector3.new(4.4, 4.6, 4.4), root.Position, color, Enum.Material.ForceField)
	aura.Transparency = 0.88
	local armL = part(model, "ArmL", Vector3.new(0.6, 2.6, 0.6), torso.Position + Vector3.new(-1.7, 0.1, 0), color, Enum.Material.SmoothPlastic)
	local armR = part(model, "ArmR", Vector3.new(0.6, 2.6, 0.6), torso.Position + Vector3.new(1.7, 0.1, 0), color, Enum.Material.SmoothPlastic)
	weld(model, root, torso)
	weld(model, root, head)
	weld(model, root, hair)
	weld(model, root, crest)
	weld(model, root, aura)
	weld(model, root, armL)
	weld(model, root, armR)
	local light = Instance.new("PointLight")
	light.Color = color
	light.Range = 9
	light.Brightness = 1.0
	light.Parent = crest
	local plate = Instance.new("BillboardGui")
	plate.Size = UDim2.fromOffset(160, 30)
	plate.StudsOffset = Vector3.new(0, 4.2, 0)
	plate.AlwaysOnTop = true
	plate.MaxDistance = 45
	plate.Parent = head
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBold
	label.Text = string.upper(leader.name) .. " · " .. leader.element
	label.TextColor3 = color
	label.TextSize = 10
	label.TextStrokeTransparency = 0.45
	label.Parent = plate
	root:SetAttribute("CompanionFor", leader.id)
	return model, root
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
	local model, root = build_model(leader)
	local character = player.Character
	local base = character and character:FindFirstChild("HumanoidRootPart")
	local position = if base and base:IsA("BasePart") then base.Position + Vector3.new(3, 0, 4) else Vector3.new(0, 2, 0)
	model:PivotTo(CFrame.new(position))
	model.Parent = workspace:FindFirstChild("HiddenGemsWorld") or workspace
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
				if not root or not root:IsA("BasePart") or not companion.model.Parent then
					if not player.Parent then
						remove(player)
					end
					continue
				end
				-- Follow at a short lag. The clamp keeps a respawn or a teleport from
				-- dragging the companion through the world.
				local target = root.Position + root.CFrame.LookVector * -5 + Vector3.new(2.5, 0, 0)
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
