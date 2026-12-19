--!nonstrict
-- StarterPlayerScripts/BetaClient/UndergroundLight
-- Pass 123, rewritten in pass 135, rewritten again in pass 139.
--
-- What it is now: the cave light for THIS player. A cave gets dark on the screen of the player who is
-- inside it, inside a named area (LightZone_Mine, LightZone_Vault, LightZone_DeepHall), the smallest
-- area wins, and every change fades over 0.4 s. Nothing here reads a height: the areas are boxes
-- measured from the built parts by Shared/CaveLight.
--
-- Why it may write Lighting at all: a Lighting write on a client stays on that client. To keep the
-- server from writing over it, the server holds the surface clock while any player is underground
-- (workspace.HG_DarkZone, set by ZoneLight) - so this is the only writer while a cave player is in.
-- The town's day cycle is untouched and nobody else's screen changes.
--
-- The pass-135 note below is history, kept so nobody repeats it: per-player light failed then because
-- the SERVER also wrote the light, four times a second, and the two fought. One local writer and a
-- held surface clock do not fight.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Lighting = game:GetService("Lighting")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local CaveLight = require(Shared:WaitForChild("CaveLight"))

local caveSync = ReplicatedStorage:FindFirstChild("HG_CaveSync")
if not caveSync then
	local ok, found = pcall(function()
		return ReplicatedStorage:WaitForChild("HG_CaveSync", 5)
	end)
	if ok then
		caveSync = found
	end
end

local function askServer()
	if caveSync and caveSync:IsA("RemoteEvent") then
		pcall(function()
			caveSync:FireServer()
		end)
	end
end

local player = Players.LocalPlayer

local areas = nil
local areasAt = 0

-- Pass 172: a good box list is kept for good; it is rebuilt only when the server republishes an attribute,
-- or on a 10 s backoff after a failed measurement, so an outside player no longer re-measures the map forever.
local function invalidateAreas()
	areas = nil
	areasAt = 0
end
for _, name in ipairs(CaveLight.NAMES) do
	workspace:GetAttributeChangedSignal(string.format("HG_%s_Min", name)):Connect(invalidateAreas)
	workspace:GetAttributeChangedSignal(string.format("HG_%s_Max", name)):Connect(invalidateAreas)
end

local function finiteBoxPoint(v): boolean
	return typeof(v) == "Vector3" and v.X == v.X and v.Y == v.Y and v.Z == v.Z
		and math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge
end

local function freshAreas()
	if areas then
		return areas
	end
	local now = os.clock()
	if areasAt > 0 and now - areasAt < 10 then
		return nil
	end
	-- the server measured the boxes once and published them; both sides then use the same geometry
	local published = {}
	local allThere = true
	for _, name in ipairs(CaveLight.NAMES) do
		local lo = workspace:GetAttribute(string.format("HG_%s_Min", name))
		local hi = workspace:GetAttribute(string.format("HG_%s_Max", name))
		if finiteBoxPoint(lo) and finiteBoxPoint(hi) then
			table.insert(published, { name = name, box = CaveLight.box(lo.X, lo.Y, lo.Z, hi.X, hi.Y, hi.Z) })
		else
			allThere = false
		end
	end
	if allThere and #published == #CaveLight.NAMES then
		areas = published
	else
		local ok, result = pcall(CaveLight.measure)
		areas = if ok then result else nil
	end
	areasAt = now
	return areas
end

local function positionOf()
	local character = player.Character
	local root = character and (character:FindFirstChild("HumanoidRootPart") or character.PrimaryPart)
	if not root or not root:IsDescendantOf(workspace) then
		return nil
	end
	return root.Position
end

-- The surface look this player last saw. It is what the fade comes back to, and it is refreshed
-- while the player is outside, so a change of hour is picked up.
local surface = nil
local function readSurface()
	return {
		brightness = Lighting.Brightness,
		ambient = Lighting.Ambient,
		outdoor = Lighting.OutdoorAmbient,
		fog = Lighting.FogColor,
		fogStart = Lighting.FogStart,
		fogEnd = Lighting.FogEnd,
		exposure = Lighting.ExposureCompensation,
		atmosDensity = (function() local a = Lighting:FindFirstChildOfClass("Atmosphere") return a and a.Density or nil end)(),
		atmosHaze = (function() local a = Lighting:FindFirstChildOfClass("Atmosphere") return a and a.Haze or nil end)(),
		atmosColor = (function() local a = Lighting:FindFirstChildOfClass("Atmosphere") return a and a.Color or nil end)(),
	}
end
surface = readSurface()

-- One local grade for the cave picture. It is made once and never touches a shared object.
local grade = Lighting:FindFirstChild("CaveGrade")
if not grade then
	grade = Instance.new("ColorCorrectionEffect")
	grade.Name = "CaveGrade"
	grade.Brightness = 0
	grade.Contrast = 0
	grade.Saturation = 0
	grade.Enabled = false
	grade.Parent = Lighting
end

local area = nil
local activePreset = nil
local fading = false
local fade = { light = nil, atmos = nil, grade = nil, token = 0 }

local function cancelTween(field: string)
	local old = fade[field]
	fade[field] = nil
	if old then
		old:Cancel()
	end
end

local function fadeTo(target, preset)
	-- Pass 172: one fade owns Lighting at a time. Cancelling the old tween and keying Completed to the
-- current tween stops an earlier Completed from clearing `fading` while the new fade is still running.
	cancelTween("light")
	cancelTween("atmos")
	cancelTween("grade")
	fade.token += 1
	local goal = {
		Brightness = target.brightness,
		Ambient = target.ambient,
		OutdoorAmbient = target.outdoor,
		FogColor = target.fog,
		FogStart = target.fogStart,
		FogEnd = target.fogEnd,
		ExposureCompensation = target.exposure,
	}
	-- Brightness pass 3: the clock is NOT moved for a cave preset. Setting ClockTime to the preset's
	-- night hour (19.0) turned the whole sky to night with stars, so a player at the mine mouth or
	-- the descent gate saw a starry night sky in the middle of the day. The cave stays dark through
	-- brightness, ambient, fog and atmosphere only; the surface hour and its sky stay natural.
	fading = true
	local tween = TweenService:Create(Lighting, TweenInfo.new(CaveLight.FADE, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), goal)
	fade.light = tween
	local completed = nil
	completed = tween.Completed:Connect(function()
		if completed then
			completed:Disconnect()
		end
		if fade.light == tween then
			fade.light = nil
			fading = false
		end
	end)
	tween:Play()
	pcall(function()
		local atmos = Lighting:FindFirstChildOfClass("Atmosphere")
		if atmos then
			local atmosTween = TweenService:Create(atmos, TweenInfo.new(CaveLight.FADE), {
				Density = if preset then preset.atmosDensity elseif type(surface.atmosDensity) == "number" then surface.atmosDensity else atmos.Density,
				Haze = if preset then preset.atmosHaze elseif type(surface.atmosHaze) == "number" then surface.atmosHaze else atmos.Haze,
				Color = if preset then CaveLight.colour(preset.atmosColour) else (surface.atmosColor or atmos.Color),
			})
			fade.atmos = atmosTween
			atmosTween:Play()
		end
		local gradeTween = TweenService:Create(grade, TweenInfo.new(CaveLight.FADE), {
			Enabled = true,
			Contrast = if preset then 0.10 else 0,
			Saturation = if preset then 0.06 else 0,
		})
		fade.grade = gradeTween
		gradeTween:Play()
	end)
end

local function enter(name)
	local preset = CaveLight.preset(name)
	if not preset then
		return
	end
	activePreset = preset
	fadeTo({
		brightness = preset.brightness,
		ambient = CaveLight.colour(preset.ambient),
		outdoor = CaveLight.colour(preset.outdoor),
		fog = CaveLight.colour(preset.fog),
		fogStart = preset.fogStart,
		fogEnd = preset.fogEnd,
		exposure = preset.exposure,
	}, preset)
	workspace:SetAttribute("HG_CaveArea", name)
	print(string.format("[Cave] %s: this player's screen fades to its fixed look over %.1f s", name, CaveLight.FADE))
end

local function leave(name)
	activePreset = nil
	fadeTo(surface, nil)
	-- the clock comes back from the server's own hour, so the sun returns where the town has it
	local hour = workspace:GetAttribute("HG_Hour")
	if type(hour) == "number" and hour == hour and hour ~= math.huge and hour ~= -math.huge then
		Lighting.ClockTime = hour
	end
	workspace:SetAttribute("HG_CaveArea", nil)
	print(string.format("[Cave] out of %s: the surface look comes back over %.1f s", tostring(name), CaveLight.FADE))
end

local accrued = 0
local sample = 0

RunService.Heartbeat:Connect(function(dt)
	-- Brightness pass 3: no forced cave clock here either. The surface hour is left alone, so the
	-- sky never flips to stars when a player walks into a cave or down a descent gate.
	if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then
		return
	end
	accrued += dt
	if accrued < 0.2 then
		return
	end
	accrued = 0
	local position = positionOf()
	if not position then
		return
	end
	-- while outside and settled, keep the return look fresh
	if not area and not fading then
		sample += 0.2
		if sample >= 1 then
			sample = 0
			surface = readSurface()
		end
	end
	-- Pass 11 round 4: while the area list is on its 10 s backoff there is no answer yet, so keep
	-- the area the player already has instead of treating nil as the surface and leaving the cave.
	local areasNow = freshAreas()
	if not areasNow then
		return
	end
	local here = CaveLight.pick(position, areasNow)
	if here == area then
		return
	end
	local was = area
	area = here
	workspace:SetAttribute("HG_Zone", if here then "cavern" else "surface")
	askServer()
	if here then
		surface = if was == nil then readSurface() else surface
		enter(here)
	else
		leave(was)
	end
end)

workspace:SetAttribute("HG_Zone", "surface")
print("[Cave] cave light ready: LightZone_Mine, LightZone_Vault, LightZone_DeepHall, smallest wins, "
	.. tostring(CaveLight.FADE) .. " s fade, this client only")
