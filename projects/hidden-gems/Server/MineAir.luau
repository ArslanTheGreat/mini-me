--!nonstrict
-- ServerScriptService/BetaServer/MineAir
-- Pass 133: the air of the mine. Dust and a sound when the pick lands, a settle when a core comes down,
-- and a hum on a loose core.
--
-- Cheap by design:
--  * the dust emitters and the strike sounds are one fixed pool of four, made once, so a swing never
--    makes an instance and there is no part creation per frame;
--  * one heartbeat loop serves the whole mine, 4 looks a second, and it counts its own cost so the
--    price can be reported instead of guessed.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local MineAir = {}

local CLIP = "rbxassetid://6895079853" -- the hit clip the pick already uses; the pitch says which tier
local SLOTS = 4
local TICK = 0.25 -- the mine is looked at four times a second, not every frame
local PITCH = { timber = 0.75, village = 0.8, dark = 1.15, vault = 1.85 }

local folder, slots
local hums = {}
local nextSlot = 0
local ticks, cpu, elapsed, idle = 0, 0, 0, 0
local emits, plays = 0, 0 -- proof counters: dust emitted and sounds started
local running = false

local function make()
	local existing = workspace:FindFirstChild("MineAir")
	if existing then
		-- another copy of this module already built the air: share its slots, add nothing
		folder = existing
		slots = {}
		for _, host in ipairs(existing:GetChildren()) do
			local emitter = host:FindFirstChild("Dust")
			local sound = host:FindFirstChild("Strike")
			if host:IsA("BasePart") and emitter and sound then
				table.insert(slots, { host = host, emitter = emitter, sound = sound })
			end
		end
		if #slots > 0 then
			return
		end
		existing:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "MineAir"
	folder.Parent = workspace
	slots = {}
	for i = 1, SLOTS do
		local host = Instance.new("Part")
		host.Name = "AirSlot" .. i
		host.Size = Vector3.new(0.4, 0.4, 0.4)
		host.Transparency = 1
		host.Anchored = true
		host.CanCollide = false
		host.CanQuery = false
		host.CanTouch = false
		host.CastShadow = false
		host.Parent = folder

		local emitter = Instance.new("ParticleEmitter")
		emitter.Name = "Dust"
		emitter.Texture = "rbxasset://textures/particles/smoke_main.dds"
		emitter.Color = ColorSequence.new(Color3.fromRGB(186, 178, 164))
		emitter.LightEmission = 0.15
		emitter.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.5), NumberSequenceKeypoint.new(1, 2.2) })
		emitter.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.5), NumberSequenceKeypoint.new(1, 1) })
		emitter.Lifetime = NumberRange.new(0.45, 0.85)
		emitter.Speed = NumberRange.new(1.5, 4)
		emitter.SpreadAngle = Vector2.new(55, 55)
		emitter.Acceleration = Vector3.new(0, -6, 0)
		emitter.Rate = 0
		emitter.Enabled = true
		emitter.Parent = host

		local sound = Instance.new("Sound")
		sound.Name = "Strike"
		sound.SoundId = CLIP
		sound.Volume = 0.22
		sound.RollOffMaxDistance = 60
		sound.Parent = host

		table.insert(slots, { host = host, emitter = emitter, sound = sound })
	end

	if workspace:GetAttribute("HG_MineAirLoop") then
		running = false
		return
	end
	workspace:SetAttribute("HG_MineAirLoop", true)
	RunService.Heartbeat:Connect(function(dt)
		if not running then
			return
		end
		elapsed += dt
		idle += dt
		if idle < TICK then
			return
		end
		idle = 0
		local t0 = os.clock()
		ticks += 1
		-- The hums: one volume per loose core, by distance from the player; a dead core leaves the list.
		local players = Players:GetPlayers()
		local player = players[1]
		local char = player and player.Character
		local root = char and char:FindFirstChild("HumanoidRootPart")
		local eye = root and (root :: BasePart).Position
		for i = #hums, 1, -1 do
			local hum = hums[i]
			local host = hum.sound.Parent
			if not host then
				table.remove(hums, i)
			elseif eye then
				local d = ((host :: BasePart).Position - eye).Magnitude
				hum.sound.Volume = hum.base * math.clamp(1 - d / 30, 0, 1)
			end
		end
		cpu += os.clock() - t0
		if folder and folder.Parent then
			folder:SetAttribute("Ticks", ticks)
			folder:SetAttribute("Cpu", cpu)
			folder:SetAttribute("Seconds", elapsed)
			folder:SetAttribute("Hums", #hums)
		end
	end)
end

function MineAir.start(): ()
	if not folder or not folder.Parent then
		make()
	end
	running = true
	print(string.format("[MineAir] %d slots, one loop at %d looks a second, dust and sound pooled", SLOTS, math.floor(1 / TICK + 0.5)))
end

local function slotFor()
	if not folder or not folder.Parent then
		make()
	end
	nextSlot = nextSlot % #slots + 1
	return slots[nextSlot]
end

local function finitePoint(at): boolean
	if at == nil then
		return false
	end
	local ok, x, y, z = pcall(function()
		return at.X, at.Y, at.Z
	end)
	if not ok or type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number" then
		return false
	end
	return x == x and y == y and z == z
		and math.abs(x) ~= math.huge and math.abs(y) ~= math.huge and math.abs(z) ~= math.huge
end

-- one puff of dust at a point, in the tier's tint; no instance is made
function MineAir.dust(at: Vector3, tint: Color3?, amount: number?): ()
	if not finitePoint(at) then
		return
	end
	local slot = slotFor()
	slot.host.CFrame = CFrame.new(at)
	if tint then
		slot.emitter.Color = ColorSequence.new(tint)
	end
	local n = tonumber(amount)
	if n == nil or n ~= n or n == math.huge or n == -math.huge then
		n = 10
	end
	slot.emitter:Emit(math.max(1, math.floor(n + 0.5)))
	emits += 1
	if folder then
		folder:SetAttribute("Emits", emits)
	end
end

-- a landed pick: dust and the pitched strike in one slot, so the sound is where the dust is
function MineAir.hit(at: Vector3, tier: string?, tint: Color3?): ()
	if not finitePoint(at) then
		return
	end
	local slot = slotFor()
	slot.host.CFrame = CFrame.new(at)
	if tint then
		slot.emitter.Color = ColorSequence.new(tint)
	end
	slot.emitter:Emit(12)
	slot.sound.PlaybackSpeed = PITCH[tostring(tier)] or 1
	slot.sound.Volume = 0.22
	-- Pass 7 round 11: a pooled slot reused while still playing must restart the strike.
	slot.sound:Stop()
	slot.sound.TimePosition = 0
	slot.sound:Play()
	emits += 1
	plays += 1
	if folder then
		folder:SetAttribute("Emits", emits)
		folder:SetAttribute("Played", plays)
	end
end

-- a core coming down: a small low settle, not a hit
function MineAir.settle(at: Vector3, tint: Color3?): ()
	if not finitePoint(at) then
		return
	end
	local slot = slotFor()
	slot.host.CFrame = CFrame.new(at)
	if tint then
		slot.emitter.Color = ColorSequence.new(tint)
	end
	slot.emitter:Emit(6)
	slot.sound.PlaybackSpeed = 0.45
	slot.sound.Volume = 0.12
	-- Pass 7 round 11: a pooled slot reused while still playing must restart the settle.
	slot.sound:Stop()
	slot.sound.TimePosition = 0
	slot.sound:Play()
	emits += 1
	plays += 1
	if folder then
		folder:SetAttribute("Emits", emits)
		folder:SetAttribute("Played", plays)
	end
end

-- the hum of a loose core, one sound on the core itself; the loop sets its volume
function MineAir.hum(core: BasePart, tier: string?, _tint: Color3?): ()
	if core == nil or core.Parent == nil then
		return
	end
	for _, hum in ipairs(hums) do
		if hum.sound.Parent == core then
			hum.sound.PlaybackSpeed = 0.28 * (PITCH[tostring(tier)] or 1)
			return
		end
	end
	local sound = Instance.new("Sound")
	sound.Name = "Hum"
	sound.SoundId = CLIP
	sound.Looped = true
	sound.Volume = 0
	sound.PlaybackSpeed = 0.28 * (PITCH[tostring(tier)] or 1)
	sound.Parent = core
	sound:Play()
	table.insert(hums, { sound = sound, base = 0.16 })
end

-- What the one loop costs. Reads the live folder first, so a reader in another context still sees
-- the loop that is really running.
function MineAir.cost()
	local f = workspace:FindFirstChild("MineAir")
	if f then
		local t = f:GetAttribute("Ticks")
		if type(t) == "number" then
			return {
				ticks = t,
				cpu = f:GetAttribute("Cpu") or 0,
				seconds = f:GetAttribute("Seconds") or 0,
				hums = f:GetAttribute("Hums") or 0,
				slotCount = #f:GetChildren(),
				emits = f:GetAttribute("Emits") or 0,
				plays = f:GetAttribute("Played") or 0,
			}
		end
	end
	return { ticks = ticks, cpu = cpu, seconds = elapsed, hums = #hums, slotCount = if slots then #slots else 0 }
end

function MineAir.report(): string
	local per = if elapsed > 0.5 then cpu / elapsed else 0
	return string.format("[MineAir] %d ticks, %.4f s of CPU over %.1f s of play = %.6f s per second, %d hums", ticks, cpu, elapsed, per, #hums)
end

return MineAir
