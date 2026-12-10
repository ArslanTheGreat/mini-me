--!strict
-- Server-owned v58 diving survival. The client only reads attributes; it never writes
-- oxygen, pressure damage or gear. A headless inspection can require this module without
-- starting a loop because Boot calls start() only when RunService:IsRunning().

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Abyss = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Abyss"))
local Vehicles = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Vehicles"))
local VolcanoIsle = require(script.Parent:WaitForChild("VolcanoIsle"))

export type Context = {
	getGear: (player: Player) -> number,
	notify: (player: Player, message: string) -> (),
}

type Air = {
	oxygen: number,
	lastDamage: number,
	lastWarn: number,
}

local Survival = {}
local air: { [Player]: Air } = {}
local context: Context? = nil

local function dome_points(): { Vector3 }
	local points: { Vector3 } = { Vector3.new(0, -2, 268) }
	for _, structure in Abyss.structures() do
		if structure.kind == "AirDome" or structure.kind == "SubDock" or structure.kind == "ForgeDock" then
			table.insert(points, Vector3.new(structure.at.x, structure.at.y, structure.at.z))
		end
	end
	return points
end

local DOME_POINTS = dome_points()

-- An air pocket sits on every abyss vein cluster. A deep vein needs four swings and the
-- starter tank cannot hold that long, so the trip is finished at the seam instead of on the
-- way back. This gives air only: it does not touch pressure, gear, rewards or the roll.
local VEIN_POINTS: { Vector3 } = {}
local veinRefreshAt = 0

local function refresh_vein_pockets(now: number): ()
	if now < veinRefreshAt then
		return
	end
	veinRefreshAt = now + 30
	local points: { Vector3 } = {}
	local world = workspace:FindFirstChild("HiddenGemsWorld")
	if not world then
		return
	end
	for _, item in world:GetDescendants() do
		if item:IsA("BasePart") and item:GetAttribute("Mineable") == true and item:GetAttribute("AbyssGemName") ~= nil then
			table.insert(points, item.Position)
		end
	end
	VEIN_POINTS = points
end

local function gear_for(player: Player): number
	if context then
		return context.getGear(player)
	end
	local value = player:GetAttribute("DiveGear")
	return if type(value) == "number" then math.clamp(math.floor(value), 0, 3) else 0
end

local function heat_at(position: Vector3): number
	local plan = Abyss.volcano()
	local dx = position.X - plan.x
	local dz = position.Z - plan.z
	local distance = math.sqrt(dx * dx + dz * dz)
	if distance > plan.radius or position.Y < plan.calderaY - 40 then
		return 0
	end
	return math.clamp(1 - distance / (plan.radius * 0.7), 0, 1)
end

local function publish(player: Player, state: Air): ()
	local gear = gear_for(player)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local y = if root and root:IsA("BasePart") then root.Position.Y else 0
	local heat = if root and root:IsA("BasePart") then heat_at(root.Position) else 0
	local cinder = player:GetAttribute("Zone") == "cinder"
	local zone = if cinder then nil else Abyss.zone_at(y)
	local pressure = if cinder then 0 else Abyss.pressure_at(y)
	player:SetAttribute("Oxygen", math.max(0, math.floor(state.oxygen)))
	player:SetAttribute("OxygenMax", Abyss.oxygen_for(gear))
	player:SetAttribute("DiveGear", gear)
	player:SetAttribute("Pressure", math.floor(pressure))
	player:SetAttribute("PressureRating", Abyss.rating_for(gear))
	player:SetAttribute("AbyssZone", if cinder then "cinder" elseif zone then zone.id else "surface")
	player:SetAttribute("AbyssZoneName", if cinder then "Cinder Descent" elseif zone then zone.name else "Surface")
	player:SetAttribute("Submerged", y < -2 and player:GetAttribute("Zone") ~= "cinder")
	player:SetAttribute("Heat", math.floor(heat * 100))
end

local VEIN_AIR_RANGE = 26

-- Ember Isle heat. The zones sit on the caldera floor only, so the beach, the climb and
-- the rim are outside every one: a player always has a cool route back the way they came.
local function volcano_heat(position: Vector3): boolean
	for _, zone in VolcanoIsle.heat_zones() do
		local dx = position.X - zone.x
		local dy = position.Y - zone.y
		local dz = position.Z - zone.z
		if dx * dx + dy * dy + dz * dz < zone.radius * zone.radius then
			return true
		end
	end
	return false
end

local function needs_air(_player: Player, root: BasePart): boolean
	for _, point in DOME_POINTS do
		if (root.Position - point).Magnitude < 34 then
			return true
		end
	end
	for _, point in VEIN_POINTS do
		if (root.Position - point).Magnitude < VEIN_AIR_RANGE then
			return true
		end
	end
	return false
end

-- The first deep tier drains slower so a starter tank can reach and finish one vein. The
-- deeper tiers keep the authored drain; nothing about pressure or progression changes.
local function drain_scale(y: number): number
	if y > -420 then
		return 0.55
	end
	return 1
end

function Survival.reset(player: Player): ()
	local gear = gear_for(player)
	air[player] = {
		oxygen = Abyss.oxygen_for(gear),
		lastDamage = 0,
		lastWarn = 0,
	}
	publish(player, air[player])
end

function Survival.refill(player: Player): ()
	local state = air[player]
	if not state then
		Survival.reset(player)
		state = air[player]
	end
	state.oxygen = Abyss.oxygen_for(gear_for(player))
	publish(player, state)
end

function Survival.remove(player: Player): ()
	air[player] = nil
end

function Survival.start(ctx: Context): ()
	context = ctx
	for _, player in Players:GetPlayers() do
		Survival.reset(player)
	end
	Players.PlayerAdded:Connect(function(player)
		Survival.reset(player)
		player.CharacterAdded:Connect(function()
			task.delay(0.8, function()
				Survival.reset(player)
			end)
		end)
	end)
	Players.PlayerRemoving:Connect(Survival.remove)
	if not RunService:IsRunning() then
		return
	end
	task.spawn(function()
		while true do
			task.wait(1)
			local now = os.clock()
			for player, state in pairs(air) do
				local character = player.Character
				local root = character and character:FindFirstChild("HumanoidRootPart")
				local humanoid = character and character:FindFirstChildOfClass("Humanoid")
				if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then
					local gear = gear_for(player)
					local y = root.Position.Y
					local maxAir = Abyss.oxygen_for(gear)
					-- Cinder is a dry cave expedition, not the ocean. Keep the dive meter out
					-- of it; otherwise the old -800 core would suffocate every visitor.
					if player:GetAttribute("Zone") == "cinder" then
						state.oxygen = maxAir
						publish(player, state)
						continue
					end
					local seated = humanoid.SeatPart
					-- VehicleId is the stable server-owned contract. Model names are lower-case
					-- (Vehicle_sub), so a case-sensitive name check would miss every sub.
					local vehicleId = seated and seated.Parent and seated.Parent:GetAttribute("VehicleId")
					local spec = if type(vehicleId) == "string" then Vehicles.by_id(vehicleId) else nil
					local inSub = spec ~= nil and spec.mode == "sub"
					-- A sealed hull only protects inside its authored pressure rating. The
					-- Glasswing is a shallow reef runner; the Bathysphere reaches -420 m.
					local hullSafe = inSub and spec ~= nil and y >= (spec.depth or 0)
					refresh_vein_pockets(now)
					if y > -2 or needs_air(player, root) or inSub then
						state.oxygen = maxAir
					else
						state.oxygen = math.max(0, state.oxygen - Abyss.oxygen_drain(gear, y) * drain_scale(y))
					end
					local pressure = Abyss.pressure_at(y)
					local rating = Abyss.rating_for(gear)
					if pressure > rating and not hullSafe and now - state.lastDamage > 2.2 then
						state.lastDamage = now
						humanoid:TakeDamage(5)
						if context and now - state.lastWarn > 8 then
							state.lastWarn = now
							context.notify(player, string.format("PRESSURE %d m exceeds Mk %d rating — ascend", math.floor(pressure), gear + 1))
						end
					end
					if state.oxygen <= 0 and now - state.lastDamage > 1.8 then
						state.lastDamage = now
						humanoid:TakeDamage(7)
						if context and now - state.lastWarn > 7 then
							state.lastWarn = now
							context.notify(player, "Oxygen empty — surface or find an air-dome")
						end
					end
					-- Fair heat: a visible ramp runs before any damage, so a player who steps
					-- back early never loses health, and leaving cools in under a second.
					local hot = volcano_heat(root.Position)
					local heatDt = math.clamp(now - (state.lastHeatTick or now), 0, 0.6)
					state.lastHeatTick = now
					local ramp = state.volcanoHeat or 0
					if hot then
						ramp = math.min(1, ramp + heatDt / 1.6)
					else
						ramp = math.max(0, ramp - heatDt / 0.7)
					end
					state.volcanoHeat = ramp
					player:SetAttribute("VolcanoHeat", math.floor(ramp * 100))
					player:SetAttribute("HeatWarning", hot and ramp < 1)
					player:SetAttribute("HeatBurning", hot and ramp >= 1)
					if hot and ramp < 1 and context and now - (state.lastHeatWarn or 0) > 2.5 then
						state.lastHeatWarn = now
						context.notify(player, "HEAT — step back from the caldera")
					end
					if ramp >= 1 and now - state.lastDamage > 2.6 then
						state.lastDamage = now
						humanoid:TakeDamage(4)
						if context and now - state.lastWarn > 8 then
							state.lastWarn = now
							context.notify(player, "HEAT — burning, walk back down the trail")
						end
					end
					-- The abyss caldera is a second heat hazard; this is a check against the
					-- authored island centre, not a client-provided position.
					local plan = Abyss.volcano()
					local dx = root.Position.X - plan.x
					local dz = root.Position.Z - plan.z
					if dx * dx + dz * dz < (plan.radius * 0.24) ^ 2 and y > plan.calderaY - 20 and now - state.lastDamage > 2.5 then
						state.lastDamage = now
						humanoid:TakeDamage(4)
						if context and now - state.lastWarn > 8 then
							state.lastWarn = now
							context.notify(player, "HEAT — move off the caldera rim")
						end
					end
					publish(player, state)
				end
			end
		end
	end)
end

return Survival
