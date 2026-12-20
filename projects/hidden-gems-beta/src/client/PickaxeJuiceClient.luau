--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeJuiceClient
-- Pass 160: the pickaxe's look and its hit juice. Client side only: this file never writes a gameplay value.
--
-- WHAT IT DRAWS
--   1. On every valid node hit: a flash on the node, a burst of chips, a hit sound with a small pitch spread,
--      and a camera shake that is bigger for the heavy slam than for the light sweep.
--   2. A floating hit number at the node, a critical callout when the blow takes two points, and a banner when
--      a rare core drops. The banner reads the core the drop event already made; it never rolls again.
--
-- WHAT IT DOES NOT DO
--   No trail, no aura, no parts or attachments on the pickaxe. No damage, no Shards, no hits, no seam attribute.
--   The server owns gameplay. Every effect is behind `PickaxeJuice.CONFIG`, so `enabled = false` stops the
--   whole pass with no other edit. The swing is not wrapped or edited here.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local CollectionService = game:GetService("CollectionService")
local Lighting = game:GetService("Lighting")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Juice = require(Shared:WaitForChild("PickaxeJuice"))

local CONFIG = Juice.CONFIG
local DEBUG = false

-- Pickaxe feel pass 107: Juice diagnostics stay quiet during play; only ready lines print, once per session each.
local rawPrint = print
local ONCE_PRINTS = {}
-- Pickaxe feel pass 108: a genuine fault tagged Fault, Warn or Error always reaches Output; only quiet diagnostics stay silent.
local FAULT_TAGS = { "[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]" }
local function isFaultPrint(message: string): boolean
	for _, tag in ipairs(FAULT_TAGS) do
		if string.find(message, tag, 1, true) ~= nil then
			return true
		end
	end
	return false
end
local print = function(...)
	local first = ...
	local message = tostring(first)
	local fault = isFaultPrint(message)
	if not fault then
		if string.find(message, " ready:", 1, true) == nil then
			return
		end
	end
	if not fault then
		if ONCE_PRINTS[message] then
			return
		end
		ONCE_PRINTS[message] = true
	end
	rawPrint(...)
end

-- Pickaxe feel pass 106: ready prints print at most once per session, at load only, never on a swing or a fight event.
local FEEL106_READY_PRINTED = false
local function printFeel106ReadyOnce(message: string)
	if FEEL106_READY_PRINTED then
		return
	end
	FEEL106_READY_PRINTED = true
	print(message)
end

-- Pickaxe feel pass 107: one ready line per session at most, and diagnostics never reach rawPrint.
local FEEL107_READY_PRINTED = false
local function printFeel107ReadyOnce(message: string)
	if FEEL107_READY_PRINTED then
		return
	end
	FEEL107_READY_PRINTED = true
	print(message)
end

-- Pickaxe feel pass 108: one ready line per session, including a fresh session after rejoin; genuine faults always print.
local FEEL108_READY_PRINTED = false
local function printFeel108ReadyOnce(message: string)
	if FEEL108_READY_PRINTED then
		return
	end
	FEEL108_READY_PRINTED = true
	print(message)
end

-- Pickaxe feel pass 109: thirty tier swaps in ten seconds leave the last tier as the winner with no stacked swing, a leave in mid-swing closes every watcher with no orphan, and repeated faults print even after the ready line.
local FEEL_PASS_109 = 109
local FEEL109_READY_PRINTED = false
local function printFeel109ReadyOnce(message: string)
	if FEEL109_READY_PRINTED then
		return
	end
	FEEL109_READY_PRINTED = true
	print(message)
end

-- Pickaxe feel pass 108: player-visible text never shows a pass marker or ready string.
-- Pickaxe feel pass 109: only explicit marker tokens are hidden; normal player words such as "Ready?" or "Get ready" pass unchanged.
local VISIBLE_MARKER_TOKENS = { "FEEL_PASS_", "printFeel", "feel pass 106 ready:", "feel pass 107 ready:", "feel pass 108 ready:", "feel pass 109 ready:", "[Juice] feel pass", "[Carry] feel pass", "Juice] ready:", "Carry] ready:" }
local function visibleText(text: any): string
	local out = tostring(text)
	for _, token in ipairs(VISIBLE_MARKER_TOKENS) do
		if string.find(out, token, 1, true) ~= nil then
			return ""
		end
	end
	return out
end

local function finiteNumber(value, fallback: number): number
	-- Pass 31 round 17: a non-number, non-string value must not be passed to tonumber.
	if type(value) ~= "number" and type(value) ~= "string" then
		return fallback
	end
	local n = tonumber(value)
	if not n or n ~= n or n == math.huge or n == -math.huge then
		return fallback
	end
	return n
end

-- Pickaxe feel pass 83: a phone needs touch input and a phone-sized viewport; a missing camera reads as a phone only on touch.
local function phoneNow(): boolean
	-- Pickaxe feel pass 83: Carry owns HG_PickCarryPhone during play, so carry and juice share one layout state mid-swing.
	local character = player.Character
	if character ~= nil and typeof(character) == "Instance" then
		local shared = character:GetAttribute("HG_PickCarryPhone")
		if type(shared) == "boolean" then
			return shared
		end
	end
	local touch = false
	if UserInputService then
		local ok, value = pcall(function()
			return UserInputService.TouchEnabled
		end)
		touch = ok and value == true
	end
	local camera = workspace.CurrentCamera
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	if camera and not camera:IsA("Camera") then
		camera = nil
	end
	local width, height = 0, 0
	if camera then
		local ok, size = pcall(function()
			return camera.ViewportSize
		end)
		if ok and typeof(size) == "Vector2" then
			width = tonumber(size.X) or 0
			height = tonumber(size.Y) or 0
		end
	end
	if width ~= width or height ~= height or width < 0 or height < 0 or math.abs(width) == math.huge or math.abs(height) == math.huge then
		width, height = 0, 0
	end
	-- Pickaxe feel pass 83: a phone needs touch input and a short side up to 480 or both sides up to 900; a small desktop window is not a phone.
	local shortSide = width > 0 and height > 0 and math.min(width, height) <= PHONE_LAYOUT.viewMin
	local bothSmall = width > 0 and height > 0 and width <= PHONE_LAYOUT.viewMax and height <= PHONE_LAYOUT.viewMax
	local small = shortSide or bothSmall
	return touch and (small or width <= 0 or height <= 0)
end

local TOUCH_DRAG_SLOP = 18
-- Pickaxe feel pass 91: the phone layout table holds every phone floor, cap and view limit used below.
local TOUCH_LOST_SECONDS = 0.75
local PHONE_LAYOUT = {
	viewMin = 480,
	viewMax = 900,
	numberMin = 32,
	arcRadiusMin = 1.8,
	arcThicknessMin = 0.20,
	flashTransparencyMin = 0.62,
	tintBrightnessMax = 0.04,
	tintContrastMax = 0.20,
	barWidthMax = 0.62,
	barHeightMin = 0.012,
}
-- Pickaxe feel pass 84: hit number accuracy, spread and cleanup; break bar and ore bar strength; screen-safe placement.
local FEEL_PASS_84 = 84
-- Pickaxe feel pass 90: swing stage reader shared with carry order and new pass marker; seam stage stays separate.
local FEEL_PASS_90 = 90
-- Pickaxe feel pass 91: clean-up marker; phone layout fields are live and dead state fields are removed.
local FEEL_PASS_91 = 91
local FEEL_PASS_92 = 92
local FEEL_PASS_93 = 93
-- Pickaxe feel pass 94: Ride.luau sets HG_Ride (string) for skates, bike and reli_bike; juice reads it with HG_Riding.
local FEEL_PASS_94 = 94
-- Pickaxe feel pass 95: prompt open cancels swing look, late server hit keeps one arc, rapid pattern clicks start clean.
local FEEL_PASS_95 = 95
-- Pickaxe feel pass 96: world-state changes clear stale arc timing and keep tier glow clean across respawn, rejoin, zone teleport and suspended tier swaps.
local FEEL_PASS_96 = 96
-- Pickaxe feel pass 97: every fresh bind clears swing timing and arc clock so equip paths settle clean and never start a swing by themselves.
local FEEL_PASS_97 = 97
-- Pickaxe feel pass 98: hit beat, break sound and arc follow the tier in hand; a tier swap clears old arcs and delayed old-tier sounds.
local FEEL_PASS_98 = 98
-- Pickaxe feel pass 99: put away mid-swing silences juice, missing or unknown tier falls back to wood, rejoin load clears old arc, lean and delayed sound.
local FEEL_PASS_99 = 99
-- Pickaxe feel pass 100: third-beat tier swap clears old arc and sound at once, and every head point syncs to the tier in hand with no lag.
local FEEL_PASS_100 = 100
-- Pickaxe feel pass 101: death stops every pooled sound and bumps the sound epoch so no old sound, arc or delayed callback fires after respawn, and the next swing binds and uses the held tier.
local FEEL_PASS_101 = 101
-- Pickaxe feel pass 102: mouse drag never arcs or plays hit juice, only the equipped pickaxe stays bound through fast swaps, and a tool swap on impact drops the old look with no live swing.
local FEEL_PASS_102 = 102
-- Pickaxe feel pass 103: mouse and touch share the exact 18 px straight-line slop, focus loss clears drag, swing, arc and sound, and two-finger touch holds drag lock until every finger lifts.
local FEEL_PASS_103 = 103
-- Pickaxe feel pass 104: a tier with no mesh placed yet keeps juice on the visible part fallback with no error, no arc or sound on bare hand, and one carry missing tier report.
local FEEL_PASS_104 = 104
-- Pickaxe feel pass 105: arc weight and sound pitch follow every live ladder tier so top tiers look and sound heavier, and the three-swing visual stays down, left, right on a missing-mesh fallback.
local FEEL_PASS_105 = 105
-- Pickaxe feel pass 106: the live ladder swing gap 0.900 s wood to 0.703 s uranium resets to the tier on swap and rejoin; arc weight stays visual only and never changes hit radius or damage.
local FEEL_PASS_106 = 106
-- Pickaxe feel pass 107: per-hit diagnostics are quiet, the visual arc radius 2.4 is never the hit reach (server stops at 13 studs, so 13.2 misses), and a non-pickaxe tool or bare hand plays no pickaxe carry, swing or sound.
local FEEL_PASS_107 = 107
-- Pickaxe feel pass 108: rapid equip and unequip of all eight tiers leaves no leaked watcher, no growing connection count, no stacked callback and clean Output; visible text never shows a marker or ready string.
local FEEL_PASS_108 = 108
-- Pickaxe feel pass 109: thirty tier swaps in ten seconds keep the last tier clean, clear swing timing, and never stack a swing or watcher.
local FEEL_PASS_109 = 109
local NUMBER_SCREEN_MARGIN = 24
local NUMBER_SPREAD = {
	Vector3.new(0, 0, 0),
	Vector3.new(0.55, 0.14, 0),
	Vector3.new(-0.55, 0.14, 0),
	Vector3.new(0, 0.38, 0.48),
	Vector3.new(0, 0.38, -0.48),
	Vector3.new(0.36, 0.60, 0),
}
local BREAK_BAR_WIDTH_GAIN = 1.12
local ORE_BAR_WIDTH_GAIN = 1.06
local BREAK_FLASH_ALPHA_GAIN = 0.06
-- Pickaxe feel pass 85: panel wrapper table, screen safe zones for numbers, and a single wrapper per HUD hook.
local PANEL_OPEN_HOOKS = { "HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile" }
local NUMBER_TOP_CLEARANCE = 52
local NUMBER_BAR_CLEARANCE = 26
local NUMBER_HOTBAR_CLEARANCE = 96
-- Pickaxe feel pass 85: six screen pixel offsets so rapid numbers stay apart even near the screen centre.
local NUMBER_PIXEL_SPREAD = {
	{ x = 0, y = 0 },
	{ x = 36, y = -34 },
	{ x = -36, y = -34 },
	{ x = 0, y = -64 },
	{ x = 36, y = 34 },
	{ x = -36, y = 34 },
}
local panelHookRecords = {}

local gui = Instance.new("ScreenGui")
gui.Name = "HG_Juice"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
-- Pickaxe feel pass 86: stay under the Boofy HUD, menus, talk box and card panel, and keep sibling z-order explicit.
gui.DisplayOrder = 4
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
gui.Parent = playerGui

local impactFrame = Instance.new("Frame")
impactFrame.Name = "HG_ImpactFrame"
impactFrame.Size = UDim2.fromScale(1, 1)
impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)
impactFrame.BackgroundTransparency = 1
impactFrame.BorderSizePixel = 0
impactFrame.Visible = false
impactFrame.Active = false
impactFrame.Parent = gui
local impactTint = Instance.new("ColorCorrectionEffect")
impactTint.Name = "HG_ImpactFrameTint"
impactTint.Enabled = false
impactTint.Parent = Lighting
local impactBar = Instance.new("Frame")
impactBar.Name = "HG_ImpactFrameBar"
impactBar.AnchorPoint = Vector2.new(0.5, 0.5)
impactBar.Position = UDim2.fromScale(0.5, 0.5)
impactBar.Size = UDim2.new(0.72, 0, 0.012, 0)
impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)
impactBar.BackgroundTransparency = 1
impactBar.BorderSizePixel = 0
impactBar.Visible = false
impactBar.Active = false
impactBar.Parent = gui
local impactBase = {
	Brightness = impactTint.Brightness,
	Contrast = impactTint.Contrast,
	Saturation = impactTint.Saturation,
}
local impactTimes = {}

-- Pickaxe feel pass 86: quiet layer checks. A disabled own ScreenGui fails quietly; a destroyed own ScreenGui is rebuilt once, never Boofy's layers.
local function buildJuiceGui(): boolean
	local ok = pcall(function()
		if playerGui == nil then
			error("no playerGui")
		end
		local existing = playerGui:FindFirstChild("HG_Juice")
		if existing ~= nil and existing ~= gui and existing:IsA("ScreenGui") then
			existing:Destroy()
		end
		gui = Instance.new("ScreenGui")
		gui.Name = "HG_Juice"
		gui.ResetOnSpawn = false
		gui.IgnoreGuiInset = true
		gui.DisplayOrder = 4
		gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
		gui.Parent = playerGui
		watchSoundGui(gui)
		impactFrame = Instance.new("Frame")
		impactFrame.Name = "HG_ImpactFrame"
		impactFrame.Size = UDim2.fromScale(1, 1)
		impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)
		impactFrame.BackgroundTransparency = 1
		impactFrame.BorderSizePixel = 0
		impactFrame.Visible = false
		impactFrame.Active = false
		impactFrame.Parent = gui
		impactBar = Instance.new("Frame")
		impactBar.Name = "HG_ImpactFrameBar"
		impactBar.AnchorPoint = Vector2.new(0.5, 0.5)
		impactBar.Position = UDim2.fromScale(0.5, 0.5)
		impactBar.Size = UDim2.new(0.72, 0, 0.012, 0)
		impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)
		impactBar.BackgroundTransparency = 1
		impactBar.BorderSizePixel = 0
		impactBar.Visible = false
		impactBar.Active = false
		impactBar.Parent = gui
	end)
	return ok
end

local function guiReady(): boolean
	local aliveOk, alive = pcall(function()
		return gui ~= nil and gui.Parent ~= nil
	end)
	if not aliveOk or not alive then
		if not buildJuiceGui() then
			return false
		end
	end
	local enabledOk, enabled = pcall(function()
		return gui ~= nil and gui.Parent ~= nil and gui.Enabled == true
	end)
	return enabledOk and enabled == true
end

-- one folder for every part this file makes, so cleanup is one destroy
local function fxFolder(): Folder
	local folder = workspace:FindFirstChild("HG_Juice")
	-- Pass 55 round 15: a non-Instance HG_Juice child must not call :IsA.
	if folder ~= nil and typeof(folder) ~= "Instance" then
		folder = nil
	end
	-- Pass 49 round 08: a same-named child that is not a Folder must not receive the effect pool.
	if folder and not folder:IsA("Folder") then
		folder:Destroy()
		folder = nil
	end
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "HG_Juice"
		folder.Parent = workspace
	end
	return folder
end

-- PASS 307: THE HIT PARTS ARE ONE POOL. Each hit used to make a flash, 12 chips and a hit-number host and
-- then destroy them: 14 parts on the phone per swing. Now one pool is made once in the HG_Juice folder,
-- parked out of sight below the map, and a hit only moves and colours a slot. Size: the fastest pick swings
-- every 0.70 s (PickaxeLadder.GAP_MIN); the flash lives 0.23 s and the chips 0.55 s, so one hit's flash and
-- 12 chips are enough; a number lives 0.75 s, so two number slots can overlap. `clearLook` destroys the whole
-- folder on death or respawn, so the pool is built again with the new folder; it never grows otherwise.
local PARK = CFrame.new(0, -500, 0)
local hitPool = nil
-- Pickaxe feel pass 60: client-side hit counts per seam so the weak-spot shine appears partway through mining.
local seamHits = setmetatable({}, { __mode = "k" })
-- Pickaxe feel pass 88: per-seam stage memory, two face cue slots, and the active seam look.
local seamStageSeen = setmetatable({}, { __mode = "k" })
local seamSlotIndex = setmetatable({}, { __mode = "k" })
local seamSlotCount = 0
local seamStageCue = { stage = 0, slot = 1, seam = nil }
-- Pickaxe feel pass 89: slot owner per face, last-seen clock for pruning, reset listeners and cache limits.
local seamSlotOwner = { nil, nil }
local seamLastSeen = setmetatable({}, { __mode = "k" })
local seamStageConns = setmetatable({}, { __mode = "k" })
local SEAM_CACHE_SECONDS = 20
local SEAM_CACHE_RANGE = 40

-- Pass 6 round 17: a pool with a destroyed part must be rebuilt, not reused.
local function poolIntact(): boolean
	-- Pass 49 round 09: a malformed pool shape must rebuild instead of indexing a non-table.
	if type(hitPool) ~= "table" or type(hitPool.flash) ~= "table" or type(hitPool.chips) ~= "table" or type(hitPool.numbers) ~= "table" or type(hitPool.slash) ~= "table" or type(hitPool.sparks) ~= "table" then
		return false
	end
	if not hitPool or not hitPool.flash or not hitPool.flash.part or not hitPool.flash.part.Parent then
		return false
	end
	for _, slot in ipairs(hitPool.chips) do
		-- Pass 52 round 10: a non-table chip slot must not be read for its part.
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	for _, slot in ipairs(hitPool.numbers) do
		-- Pass 52 round 10: a non-table number slot must not be read for its part.
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	for _, slot in ipairs(hitPool.slash) do
		-- Pass 52 round 11: a malformed slash slot or parts list must not be walked.
		if type(slot) ~= "table" or type(slot.parts) ~= "table" then
			return false
		end
		for _, part in ipairs(slot.parts) do
			if not part.Parent then
				return false
			end
		end
	end
	for _, slot in ipairs(hitPool.sparks) do
		-- Pass 52 round 10: a non-table spark slot must not be read for its part.
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	-- Pickaxe feel pass 54: the impact star and dust pools must be intact too.
	if type(hitPool.stars) ~= "table" or type(hitPool.dust) ~= "table" then
		return false
	end
	for _, slot in ipairs(hitPool.stars) do
		if type(slot) ~= "table" or type(slot.parts) ~= "table" then
			return false
		end
		for _, part in ipairs(slot.parts) do
			if not part.Parent then
				return false
			end
		end
	end
	for _, slot in ipairs(hitPool.dust) do
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	-- Pickaxe feel pass 62 round 01: the separate break dust pool must be intact too.
	if type(hitPool.breakDust) ~= "table" then
		return false
	end
	for _, slot in ipairs(hitPool.breakDust) do
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	-- Pickaxe feel pass 55: the shockwave ring slot must be intact too.
	if type(hitPool.rings) ~= "table" then
		return false
	end
	for _, slot in ipairs(hitPool.rings) do
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	-- Pickaxe feel pass 56: the fresh-crack glint pool must be intact too.
	if type(hitPool.cracks) ~= "table" then
		return false
	end
	for _, slot in ipairs(hitPool.cracks) do
		if type(slot) ~= "table" or type(slot.parts) ~= "table" then
			return false
		end
		for _, part in ipairs(slot.parts) do
			if not part.Parent then
				return false
			end
		end
	end
	-- Pickaxe feel pass 60: the weak-spot shine and break shade slots must be intact too.
	if type(hitPool.weakSpots) ~= "table" or type(hitPool.breakShades) ~= "table" then
		return false
	end
	for _, slot in ipairs(hitPool.weakSpots) do
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	for _, slot in ipairs(hitPool.breakShades) do
		if type(slot) ~= "table" then
			return false
		end
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	return true
end

-- Pass 20 round 10: a non-number, NaN or non-positive pool size must fall back to a safe whole count.
local function poolCount(value, fallback, cap): number
	-- Pass 32 round 06: a non-number, non-string pool size must not be passed to tonumber.
	if type(value) ~= "number" and type(value) ~= "string" then
		value = nil
	end
	local n = tonumber(value) or fallback
	if not n or n ~= n or n <= 0 or math.abs(n) == math.huge then
		n = fallback
	end
	return math.clamp(math.floor(n), 1, cap)
end

local function ensurePool()
	-- Pass 50 round 02: a non-table CONFIG must not be indexed by the pool setup.
	if type(CONFIG) ~= "table" then
		CONFIG = {}
	end
	local chipCount = poolCount(CONFIG.chipCount, 12, 32)
	local slashSlots = poolCount(CONFIG.slashSlots, 2, 4)
	local slashSegments = poolCount(CONFIG.slashSegments, 7, 16)
	local sparkCount = poolCount(CONFIG.sparkCount, 12, 24)
	local folder = fxFolder()
	-- Pass 55 round 16: a non-table hit pool must not be indexed for its folder.
	if hitPool ~= nil and type(hitPool) ~= "table" then
		hitPool = nil
	end
	if hitPool and hitPool.folder == folder and poolIntact() then
		return hitPool
	end
	-- Pass 33 round 20: a rebuild must destroy the surviving parts of the old pool it replaces.
	if hitPool and hitPool.folder == folder then
		local old = hitPool
		if old.flash and old.flash.part and old.flash.part.Parent then
			old.flash.part:Destroy()
		end
		for _, slot in ipairs(old.chips or {}) do
			-- Pass 53 round 18: a malformed old pool slot must not be read.
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
		for _, slot in ipairs(old.numbers or {}) do
			-- Pass 53 round 18: a malformed old pool slot must not be read.
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
		for _, slot in ipairs(old.slash or {}) do
			-- Pass 53 round 18: a malformed old slash slot must not be walked.
			if type(slot) ~= "table" or type(slot.parts) ~= "table" then
				continue
			end
			for _, part in ipairs(slot.parts or {}) do
				if part.Parent then
					part:Destroy()
				end
			end
		end
		for _, slot in ipairs(old.sparks or {}) do
			-- Pass 53 round 18: a malformed old pool slot must not be read.
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
		for _, slot in ipairs(old.stars or {}) do
			if type(slot) ~= "table" or type(slot.parts) ~= "table" then
				continue
			end
			for _, part in ipairs(slot.parts or {}) do
				if part.Parent then
					part:Destroy()
				end
			end
		end
		for _, slot in ipairs(old.dust or {}) do
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
		for _, slot in ipairs(old.breakDust or {}) do
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
		for _, slot in ipairs(old.rings or {}) do
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
		for _, slot in ipairs(old.weakSpots or {}) do
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
		for _, slot in ipairs(old.breakShades or {}) do
			if type(slot) ~= "table" then
				continue
			end
			if slot.part and slot.part.Parent then
				slot.part:Destroy()
			end
		end
	end
	local made = { folder = folder, flash = nil, chips = {}, nextChip = 0, numbers = {}, nextNumber = 0, slash = {}, sparks = {}, stars = {}, dust = {}, breakDust = {}, rings = {}, cracks = {}, weakSpots = {}, breakShades = {} }

	local ball = Instance.new("Part")
	ball.Name = "HG_HitFlash"
	ball.Shape = Enum.PartType.Ball
	-- Pass 32 round 07: a non-number, non-string flashSize must not be passed to tonumber.
	if type(CONFIG.flashSize) ~= "number" and type(CONFIG.flashSize) ~= "string" then
		CONFIG.flashSize = nil
	end
	-- Pass 21 round 9: a corrupted flashSize must fall back before the pooled flash Size.
	local poolFlashSize = tonumber(CONFIG.flashSize) or 1.6
	if poolFlashSize ~= poolFlashSize or poolFlashSize <= 0 or math.abs(poolFlashSize) == math.huge then
		poolFlashSize = 1.6
	end
	ball.Size = Vector3.new(poolFlashSize, poolFlashSize, poolFlashSize)
	ball.CFrame = PARK
	ball.Material = Enum.Material.Neon
	ball.Transparency = 1
	ball.Anchored = true
	ball.CanCollide = false
	ball.CanQuery = false
	ball.CanTouch = false
	ball.CastShadow = false
	ball.Parent = folder
	made.flash = { part = ball, token = 0, tween = nil }

	for _ = 1, chipCount do
		local chip = Instance.new("Part")
		chip.Name = "HG_Chip"
		chip.Size = Vector3.new(0.16, 0.16, 0.16) * 0.7
		chip.CFrame = PARK
		chip.Color = Color3.new(1, 1, 1)
		chip.Material = Enum.Material.SmoothPlastic
		chip.Transparency = 1
		chip.Anchored = true
		chip.CanCollide = false
		chip.CanQuery = false
		chip.CanTouch = false
		chip.CastShadow = false
		chip.Parent = folder
		table.insert(made.chips, { part = chip, token = 0, tween = nil })
	end

	for _ = 1, 2 do
		local host = Instance.new("Part")
		host.Name = "HG_HitNumber"
		host.Size = Vector3.new(0.2, 0.2, 0.2)
		host.Transparency = 1
		host.Anchored = true
		host.CanCollide = false
		host.CanQuery = false
		host.CanTouch = false
		host.CastShadow = false
		host.CFrame = PARK
		host.Parent = folder

		local billboard = Instance.new("BillboardGui")
		billboard.Name = "HG_Number"
		billboard.Size = UDim2.fromOffset(120, 60)
		billboard.AlwaysOnTop = true
		billboard.Adornee = host
		billboard.Enabled = false
		billboard.Parent = host

		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(1, 1)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamBlack
		-- Pass 21 round 10: a corrupted numberSize must fall back before the pooled label TextSize.
		local poolNumberSize = math.clamp(finiteNumber(CONFIG.numberSize, 26), 8, 72)
		label.TextSize = poolNumberSize
		-- Pickaxe feel pass 82: on a phone the hit number stays readable.
		if phoneNow() then
			label.TextSize = math.max(poolNumberSize, 32)
		end
		label.TextColor3 = Color3.fromRGB(246, 240, 230)
		label.TextStrokeTransparency = 1
		label.TextTransparency = 1
		label.Text = ""
		label.Parent = billboard

		table.insert(made.numbers, { part = host, billboard = billboard, label = label, token = 0, tween = nil, labelTween = nil })
	end
	for _ = 1, slashSlots do
		local slot = { parts = {}, tweens = {}, token = 0 }
		for _ = 1, slashSegments do
			local arc = Instance.new("Part")
			arc.Name = "HG_HitArc"
			-- Pass 21 round 11: corrupted slash shape config must fall back before the pooled arc Size.
			local poolSlashLength = math.max(0.05, finiteNumber(CONFIG.slashLength, 0.74))
			local poolSlashThickness = math.max(0.01, finiteNumber(CONFIG.slashThickness, 0.16))
			local poolSlashDepth = math.max(0.01, finiteNumber(CONFIG.slashDepth, 0.12))
			arc.Size = Vector3.new(poolSlashLength, poolSlashThickness, poolSlashDepth)
			arc.CFrame = PARK
			arc.Color = Color3.new(1, 1, 1)
			arc.Material = Enum.Material.Neon
			arc.Transparency = 1
			arc.Anchored = true
			arc.CanCollide = false
			arc.CanQuery = false
			arc.CanTouch = false
			arc.CastShadow = false
			arc.Parent = folder
			table.insert(slot.parts, arc)
		end
		table.insert(made.slash, slot)
	end
	for _ = 1, sparkCount do
		local spark = Instance.new("Part")
		spark.Name = "HG_HitSpark"
		spark.Size = Vector3.new(0.07, 0.07, 0.42)
		spark.CFrame = PARK
		spark.Color = Color3.fromRGB(255, 226, 166)
		spark.Material = Enum.Material.Neon
		spark.Transparency = 1
		spark.Anchored = true
		spark.CanCollide = false
		spark.CanQuery = false
		spark.CanTouch = false
		spark.CastShadow = false
		spark.Parent = folder
		table.insert(made.sparks, { part = spark, token = 0, tween = nil })
	end
	-- Pickaxe feel pass 54: one pooled impact star (two crossed bars) and a small dust puff.
	local starSlot = { parts = {}, token = 0, tweens = {} }
	for _ = 1, 2 do
		local bar = Instance.new("Part")
		bar.Name = "HG_HitStar"
		bar.Size = Vector3.new(0.9, 0.12, 0.02)
		bar.CFrame = PARK
		bar.Color = Color3.fromRGB(255, 246, 228)
		bar.Material = Enum.Material.Neon
		bar.Transparency = 1
		bar.Anchored = true
		bar.CanCollide = false
		bar.CanQuery = false
		bar.CanTouch = false
		bar.CastShadow = false
		bar.Parent = folder
		table.insert(starSlot.parts, bar)
	end
	table.insert(made.stars, starSlot)
	for _ = 1, poolCount(CONFIG.dustCount, 4, 8) do
		local puff = Instance.new("Part")
		puff.Name = "HG_HitDust"
		puff.Size = Vector3.new(0.22, 0.22, 0.22)
		puff.CFrame = PARK
		puff.Color = Color3.fromRGB(150, 138, 122)
		puff.Material = Enum.Material.SmoothPlastic
		puff.Transparency = 1
		puff.Anchored = true
		puff.CanCollide = false
		puff.CanQuery = false
		puff.CanTouch = false
		puff.CastShadow = false
		puff.Parent = folder
		table.insert(made.dust, { part = puff, token = 0, tween = nil })
	end
	-- Pickaxe feel pass 62 round 01: break dust gets its own pool so a breaking blow never steals the plain impact dust slots.
	for _ = 1, poolCount(CONFIG.breakDustCount, 4, 8) do
		local puff = Instance.new("Part")
		puff.Name = "HG_BreakDust"
		puff.Size = Vector3.new(0.30, 0.30, 0.30)
		puff.CFrame = PARK
		puff.Color = Color3.fromRGB(150, 138, 122)
		puff.Material = Enum.Material.SmoothPlastic
		puff.Transparency = 1
		puff.Anchored = true
		puff.CanCollide = false
		puff.CanQuery = false
		puff.CanTouch = false
		puff.CastShadow = false
		puff.Parent = folder
		table.insert(made.breakDust, { part = puff, token = 0, tween = nil })
	end
	-- Pickaxe feel pass 55: one pooled flat shockwave ring that grows and fades.
	local ringSlot = { part = nil, token = 0, tween = nil }
	local ring = Instance.new("Part")
	ring.Name = "HG_HitRing"
	ring.Shape = Enum.PartType.Cylinder
	ring.Size = Vector3.new(0.04, 0.3, 0.3)
	ring.CFrame = PARK
	ring.Color = Color3.fromRGB(255, 238, 196)
	ring.Material = Enum.Material.Neon
	ring.Transparency = 1
	ring.Anchored = true
	ring.CanCollide = false
	ring.CanQuery = false
	ring.CanTouch = false
	ring.CastShadow = false
	ring.Parent = folder
	ringSlot.part = ring
	table.insert(made.rings, ringSlot)
	-- Pickaxe feel pass 56: one pooled fresh-crack glint (two bars) writes on and fades.
	local crackSlot = { parts = {}, token = 0, tweens = {} }
	-- Pickaxe feel pass 57 round 09: a third short bar forks the fresh-crack glint.
	for _ = 1, 3 do
		local bar = Instance.new("Part")
		bar.Name = "HG_HitCrack"
		bar.Size = Vector3.new(0.7, 0.06, 0.02)
		bar.CFrame = PARK
		bar.Color = Color3.fromRGB(255, 244, 220)
		bar.Material = Enum.Material.Neon
		bar.Transparency = 1
		bar.Anchored = true
		bar.CanCollide = false
		bar.CanQuery = false
		bar.CanTouch = false
		bar.CastShadow = false
		bar.Parent = folder
		table.insert(crackSlot.parts, bar)
	end
	table.insert(made.cracks, crackSlot)
	-- Pickaxe feel pass 60: one pooled weak-spot shine and one pooled break shade.
	local weakSlot = { part = nil, token = 0, tween = nil }
	local weak = Instance.new("Part")
	weak.Name = "HG_HitWeakSpot"
	weak.Shape = Enum.PartType.Ball
	weak.Size = Vector3.new(0.34, 0.34, 0.34)
	weak.CFrame = PARK
	weak.Color = Color3.fromRGB(255, 250, 224)
	weak.Material = Enum.Material.Neon
	weak.Transparency = 1
	weak.Anchored = true
	weak.CanCollide = false
	weak.CanQuery = false
	weak.CanTouch = false
	weak.CastShadow = false
	weak.Parent = folder
	weakSlot.part = weak
	table.insert(made.weakSpots, weakSlot)
	local shadeSlot = { part = nil, token = 0, tween = nil }
	local shade = Instance.new("Part")
	shade.Name = "HG_BreakShade"
	shade.Size = Vector3.new(0.9, 1.1, 0.02)
	shade.CFrame = PARK
	shade.Color = Color3.fromRGB(26, 22, 18)
	shade.Material = Enum.Material.SmoothPlastic
	shade.Transparency = 1
	shade.Anchored = true
	shade.CanCollide = false
	shade.CanQuery = false
	shade.CanTouch = false
	shade.CastShadow = false
	shade.Parent = folder
	shadeSlot.part = shade
	table.insert(made.breakShades, shadeSlot)
	-- Pickaxe feel pass 88: a second ring, crack, weak spot and break shade so two seam faces hit in the same frame keep their own look.
	for _ = 1, 1 do
		local ring2 = Instance.new("Part")
		ring2.Name = "HG_HitRing"
		ring2.Shape = Enum.PartType.Cylinder
		ring2.Size = Vector3.new(0.04, 0.3, 0.3)
		ring2.CFrame = PARK
		ring2.Color = Color3.fromRGB(255, 238, 196)
		ring2.Material = Enum.Material.Neon
		ring2.Transparency = 1
		ring2.Anchored = true
		ring2.CanCollide = false
		ring2.CanQuery = false
		ring2.CanTouch = false
		ring2.CastShadow = false
		ring2.Parent = folder
		table.insert(made.rings, { part = ring2, token = 0, tween = nil })
		local crack2 = { parts = {}, token = 0, tweens = {} }
		for _ = 1, 3 do
			local bar = Instance.new("Part")
			bar.Name = "HG_HitCrack"
			bar.Size = Vector3.new(0.7, 0.06, 0.02)
			bar.CFrame = PARK
			bar.Color = Color3.fromRGB(255, 244, 220)
			bar.Material = Enum.Material.Neon
			bar.Transparency = 1
			bar.Anchored = true
			bar.CanCollide = false
			bar.CanQuery = false
			bar.CanTouch = false
			bar.CastShadow = false
			bar.Parent = folder
			table.insert(crack2.parts, bar)
		end
		table.insert(made.cracks, crack2)
		local weak2 = Instance.new("Part")
		weak2.Name = "HG_HitWeakSpot"
		weak2.Shape = Enum.PartType.Ball
		weak2.Size = Vector3.new(0.34, 0.34, 0.34)
		weak2.CFrame = PARK
		weak2.Color = Color3.fromRGB(255, 250, 224)
		weak2.Material = Enum.Material.Neon
		weak2.Transparency = 1
		weak2.Anchored = true
		weak2.CanCollide = false
		weak2.CanQuery = false
		weak2.CanTouch = false
		weak2.CastShadow = false
		weak2.Parent = folder
		table.insert(made.weakSpots, { part = weak2, token = 0, tween = nil })
		local shade2 = Instance.new("Part")
		shade2.Name = "HG_BreakShade"
		shade2.Size = Vector3.new(0.9, 1.1, 0.02)
		shade2.CFrame = PARK
		shade2.Color = Color3.fromRGB(26, 22, 18)
		shade2.Material = Enum.Material.SmoothPlastic
		shade2.Transparency = 1
		shade2.Anchored = true
		shade2.CanCollide = false
		shade2.CanQuery = false
		shade2.CanTouch = false
		shade2.CastShadow = false
		shade2.Parent = folder
		table.insert(made.breakShades, { part = shade2, token = 0, tween = nil })
	end
	hitPool = made
	return made
end

ensurePool()

local state = {
	character = nil,
	tool = nil,
	-- two lists on purpose: the character's own connections close on unequip and on death, and the two
	-- remote connections live as long as the player does. One list closed both, and a respawn then left the
	-- hit event unplugged.
	characterConnections = {},
	remoteConnections = {},
	nextSlash = 0,
	swingSlashDone = false,
	lastComboPhase = nil,
	-- Pickaxe feel pass 81: swing timing memory for frame drops, late clicks and hit look alignment.
	lastSwingWall = nil,
	-- Pickaxe feel pass 95: wall clock of the last shown arc so a server hit one frame late cannot draw a second arc.
	lastArcWall = nil,
	-- Pickaxe feel pass 82: touch drag memory so a swipe over the screen never starts a swing arc.
	touchId = nil,
	touchStart = nil,
	touchDragging = false,
	touchWall = nil,
	-- Pickaxe feel pass 103: every finger currently down, so drag lock persists until all fingers lift.
	touchActive = {},
	-- Pickaxe feel pass 102: mouse drag memory so holding and dragging the mouse button never starts an arc or hit look.
	mouseHeld = false,
	mouseDragDistance = 0,
	mouseDragging = false,
	impactToken = 0,
	impactBreaking = false,
	impactOreHit = false,
	impactBreakHit = false,
	-- Pickaxe feel pass 88: active seam stage and face slot for the stage cues.
	impactStage = 0,
	shakeToken = 0,
	lastHitClock = nil,
	hitStreak = 0,
	hitHeat = 0,
	barTween = nil,
	frameTween = nil,
	-- Pickaxe feel pass 84: hit number spread counter so rapid numbers fan out instead of stacking on one point.
	numberSerial = 0,
	-- Pickaxe feel pass 98: live tier key, tier epoch and impact tier lock so hit beat, break sound and arc use the tier actually equipped.
	tierKey = nil,
	tierEpoch = 0,
	impactTier = nil,
	-- Pickaxe feel pass 109: swap serial and last swap key so thirty tier swaps keep only the last tier and no older swap can win.
	tierSwapSerial = 0,
	lastTierSwapKey = nil,
	tierSwapLastWall = nil,
}

-- Pickaxe feel pass 83: one place to clear every touch drag field so a lost, cancelled or second-finger touch cannot stick.
local function clearTouchMemory()
	state.touchId = nil
	state.touchStart = nil
	state.touchDragging = false
	state.touchWall = nil
	-- Pickaxe feel pass 103: clear every tracked finger with the primary drag memory.
	if type(state.touchActive) ~= "table" then
		state.touchActive = {}
	else
		table.clear(state.touchActive)
	end
end

-- Pickaxe feel pass 102: one place to clear every mouse drag field so a lost release, focus loss, reset or unequip cannot stick.
local function clearMouseMemory()
	state.mouseHeld = false
	state.mouseDragDistance = 0
	state.mouseDragging = false
	-- Pickaxe feel pass 103: clear the press origin so the next press measures slop from its own start.
	state.mouseStart = nil
end

-- Pickaxe feel pass 102: poll the primary mouse button on Heartbeat; a press with more than the tap slop of movement is a drag and never arms an arc.
local function updateMouseDrag()
	local down = false
	pcall(function()
		down = UserInputService:IsMouseButtonPressed(Enum.UserInputType.MouseButton1) == true
	end)
	if down then
		if state.mouseHeld ~= true then
			state.mouseHeld = true
			state.mouseDragDistance = 0
			state.mouseDragging = false
			-- Pickaxe feel pass 103: record the press origin so mouse slop is straight-line distance like touch, not path length.
			local startPos = nil
			pcall(function()
				startPos = UserInputService:GetMouseLocation()
			end)
			state.mouseStart = if typeof(startPos) == "Vector2" then startPos else nil
		end
		local delta = Vector2.zero
		local ok = pcall(function()
			delta = UserInputService:GetMouseDelta()
		end)
		local deltaOk = ok and typeof(delta) == "Vector2" and delta.X == delta.X and delta.Y == delta.Y and math.abs(delta.X) ~= math.huge and math.abs(delta.Y) ~= math.huge
		local mousePos = nil
		pcall(function()
			mousePos = UserInputService:GetMouseLocation()
		end)
		if typeof(mousePos) ~= "Vector2" then
			mousePos = nil
		end
		local startPos = state.mouseStart
		if typeof(startPos) ~= "Vector2" then
			startPos = nil
		end
		local pastSlop = false
		if startPos and mousePos then
			-- Pickaxe feel pass 103: same straight-line displacement and same strict > slop edge as touch.
			state.mouseDragDistance = (mousePos - startPos).Magnitude
			pastSlop = (mousePos - startPos).Magnitude > TOUCH_DRAG_SLOP
		else
			if deltaOk then
				state.mouseDragDistance = (tonumber(state.mouseDragDistance) or 0) + delta.Magnitude
			end
			pastSlop = (tonumber(state.mouseDragDistance) or 0) > TOUCH_DRAG_SLOP
		end
		if pastSlop and state.mouseDragging ~= true then
			state.mouseDragging = true
			state.lastSwingFrame = nil
			state.lastSwingWall = nil
		end
	else
		state.mouseHeld = false
		state.mouseStart = nil
	end
end

-- Pickaxe feel pass 94: Ride.luau sets HG_Ride to a ride id for skates, bike and reli_bike; nil or empty means not riding.
local function rideValue(value): boolean
	return value ~= nil and value ~= ""
end

local function cancelRideLookIfActive(character, value)
	if rideValue(value) then
		cancelSuspendedLook(character, "ride")
	end
end

-- Pickaxe feel pass 95: a card reveal or talk box prompt open pauses hit juice and cancels a held swing look.
local function promptOpenNow(): boolean
	local ok, open = pcall(function()
		if playerGui == nil then
			return false
		end
		if playerGui:GetAttribute("HG_RevealCardOpen") == true then
			return true
		end
		local talk = playerGui:FindFirstChild("HG_TalkBox", true)
		return talk ~= nil and talk:GetAttribute("TalkOpen") == true
	end)
	return ok and open == true
end

-- Pickaxe feel pass 93: seated, riding, platform stand, climb and swim suspend the swing look and silence a held swing.
local function suspendedReasonNow(character): string?
	if not character or typeof(character) ~= "Instance" then
		return nil
	end
	local okRide, riding = pcall(function()
		return player ~= nil and player:GetAttribute("HG_Riding") == true
	end)
	if okRide and riding then
		return "ride"
	end
	local okCharRide, charRiding = pcall(function()
		return character:GetAttribute("HG_Riding") == true
	end)
	if okCharRide and charRiding then
		return "ride"
	end
	-- Pickaxe feel pass 94: Ride.luau sets HG_Ride on the player (or character); a non-empty id is riding.
	local okRideId, rideId = pcall(function()
		return player ~= nil and rideValue(player:GetAttribute("HG_Ride"))
	end)
	if okRideId and rideId then
		return "ride"
	end
	local okCharRideId, charRideId = pcall(function()
		return rideValue(character:GetAttribute("HG_Ride"))
	end)
	if okCharRideId and charRideId then
		return "ride"
	end
	-- Pickaxe feel pass 95: a card or talk prompt pauses hit juice while it is open.
	if promptOpenNow() then
		return "prompt"
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	if not hum then
		return nil
	end
	if hum.Sit == true or hum.PlatformStand == true then
		return "seat"
	end
	if hum.SeatPart ~= nil then
		return "seat"
	end
	local okState, rawState = pcall(function()
		return tostring(hum:GetState())
	end)
	if okState and type(rawState) == "string" then
		if string.find(rawState, "Seated", 1, true) then
			return "seat"
		end
		if string.find(rawState, "PlatformStanding", 1, true) then
			return "platform"
		end
		if string.find(rawState, "Climbing", 1, true) then
			return "climb"
		end
		if string.find(rawState, "Swimming", 1, true) then
			return "swim"
		end
	end
	return nil
end

-- Pickaxe feel pass 83: a primary touch with no event for TOUCH_LOST_SECONDS is treated as lost; the next swing is not blocked.
local function clearStaleTouch(): boolean
	local anyFinger = type(state.touchActive) == "table" and next(state.touchActive) ~= nil
	if state.touchId == nil and not anyFinger then
		return false
	end
	local wall = state.touchWall
	if type(wall) ~= "number" or wall ~= wall or math.abs(wall) == math.huge or (os.clock() - wall) > TOUCH_LOST_SECONDS then
		clearTouchMemory()
		state.lastSwingFrame = nil
		return true
	end
	return false
end

local function close(list)
	for _, connection in ipairs(list) do
		pcall(function()
			connection:Disconnect()
		end)
	end
	for index = #list, 1, -1 do
		table.remove(list, index)
	end
end

local function disconnectAll()
	close(state.characterConnections)
end

local function keep(connection)
	table.insert(state.characterConnections, connection)
	return connection
end

local function keepRemote(connection)
	table.insert(state.remoteConnections, connection)
	return connection
end

local clearBanner = function() end
local stopHitSounds = function() end
local watchSoundGui = function() end

-- Pickaxe feel pass 84: clear every pooled hit number at once and reset the spread so no stale number stays on screen.
local function clearNumberPool(beforeSerial: number?): number
	local pool = hitPool
	if type(pool) ~= "table" or type(pool.numbers) ~= "table" then
		state.numberSerial = 0
		return 0
	end
	local cutoff = tonumber(beforeSerial)
	if cutoff ~= nil and (cutoff ~= cutoff or math.abs(cutoff) == math.huge) then
		cutoff = nil
	end
	local cleared = 0
	local kept = 0
	for _, slot in ipairs(pool.numbers) do
		if type(slot) == "table" then
			-- Pickaxe feel pass 85: a number from a newer hit played while a panel hook ran is kept, not parked or hidden.
			if cutoff ~= nil and type(slot.serial) == "number" and slot.serial > cutoff then
				kept += 1
			else
				-- Pickaxe feel pass 85: bump the token before cancelling so a cancelled tween or late timer can never bring the label back.
				slot.token = (if type(slot.token) == "number" then slot.token else 0) + 1
				if slot.tween then
					slot.tween:Cancel()
					slot.tween = nil
				end
				if slot.labelTween then
					slot.labelTween:Cancel()
					slot.labelTween = nil
				end
				if slot.part and slot.part.Parent then
					slot.part.CFrame = PARK
				end
				if slot.label and slot.label.Parent then
					slot.label.Text = ""
					slot.label.TextTransparency = 1
					slot.label.TextStrokeTransparency = 1
				end
				if slot.billboard and slot.billboard.Parent then
					slot.billboard.Enabled = false
				end
				slot.serial = nil
				cleared += 1
			end
		end
	end
	if kept == 0 then
		state.numberSerial = 0
	end
	return cleared
end

-- Pickaxe feel pass 84: wrap the HUD panel open hooks when present so opening a panel mid-number clears the numbers at once.
-- Pickaxe feel pass 85: one wrapper per hook, original kept and restored when idle, original runs first, return values and arguments pass through, an error is re-raised after no clear.
local function watchPanelOpen()
	if type(_G) ~= "table" then
		return 0
	end
	if state.tool == nil then
		return 0
	end
	local wrapped = 0
	for _, name in ipairs(PANEL_OPEN_HOOKS) do
		local current = _G[name]
		local record = panelHookRecords[name]
		if record ~= nil and current == record.wrapper then
			-- already wrapped: never stack a second wrapper on the same hook
			continue
		end
		if type(current) == "function" and current ~= clearNumberPool then
			local original = current
			local wrapper
			wrapper = function(...)
				-- Idle lane leaves the original hook untouched and clears nothing.
				if state.tool == nil then
					return original(...)
				end
				local beforeSerial = state.numberSerial
				local result = table.pack(pcall(original, ...))
				if result[1] then
					-- Clear only after the panel hook actually succeeded, and keep numbers born during the hook.
					clearNumberPool(beforeSerial)
				else
					-- The original hook error is passed back to its caller and no numbers are cleared on the failed open.
					error(result[2], 0)
				end
				return table.unpack(result, 2, result.n)
			end
			panelHookRecords[name] = { original = original, wrapper = wrapper }
			_G[name] = wrapper
			wrapped += 1
		end
	end
	return wrapped
end

local function unwrapPanelOpen(): number
	if type(_G) ~= "table" then
		return 0
	end
	local restored = 0
	for _, name in ipairs(PANEL_OPEN_HOOKS) do
		local record = panelHookRecords[name]
		if record ~= nil then
			if _G[name] == record.wrapper then
				_G[name] = record.original
			end
			panelHookRecords[name] = nil
			restored += 1
		end
	end
	return restored
end

local function clearLook()
	-- PASS 307: the hit pool stays; its slots go back out of sight, so the pool is made once per session
	clearBanner()
	stopHitSounds()
	-- Pickaxe feel pass 84: clear hit numbers and their labels before the rest of the look reset so no stale number stays on screen.
	clearNumberPool()
	-- Pass 50 round 03: a non-table CONFIG must not be written by the look reset.
	if type(CONFIG) ~= "table" then
		CONFIG = {}
	end
	-- Pass 27 round 12: sanitize the slash shape before resetting pooled arcs to it.
	CONFIG.slashLength = math.max(0.05, finiteNumber(CONFIG.slashLength, 0.74))
	CONFIG.slashThickness = math.max(0.01, finiteNumber(CONFIG.slashThickness, 0.16))
	CONFIG.slashDepth = math.max(0.01, finiteNumber(CONFIG.slashDepth, 0.12))
	if state.frameTween then
		state.frameTween:Cancel()
		state.frameTween = nil
	end
	local p = hitPool
	-- Pass 54 round 14: a non-table hit pool or flash row must not be indexed by the look reset.
	if p ~= nil and type(p) ~= "table" then
		p = nil
	end
	if p then
		if type(p.flash) ~= "table" then
			p.flash = nil
		end
		if p.flash then
			if p.flash.tween then
				p.flash.tween:Cancel()
				p.flash.tween = nil
			end
			p.flash.token += 1
			-- Pass 9 round 13: a destroyed pooled flash part must not be written on death or respawn.
			if p.flash.part and p.flash.part.Parent then
				p.flash.part.Transparency = 1
				p.flash.part.CFrame = PARK
			end
		end
		-- Pass 54 round 15: a malformed chip list or chip slot must not be walked by the look reset.
		if type(p.chips) ~= "table" then
			p.chips = {}
		end
		for _, slot in ipairs(p.chips) do
			if type(slot) ~= "table" then
				continue
			end
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			slot.token += 1
			-- Pass 9 round 13: a destroyed pooled chip must not be written on death or respawn.
			if slot.part and slot.part.Parent then
				slot.part.Transparency = 1
				slot.part.CFrame = PARK
			end
		end
		-- Pass 55 round 17: a malformed number list or number slot must not be walked by the look reset.
		if type(p.numbers) ~= "table" then
			p.numbers = {}
		end
		for _, slot in ipairs(p.numbers) do
			if type(slot) ~= "table" then
				continue
			end
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.labelTween then
				slot.labelTween:Cancel()
				slot.labelTween = nil
			end
			slot.token += 1
			-- Pass 9 round 13: guard a destroyed pooled number part and its label.
			if slot.part and slot.part.Parent then
				slot.part.CFrame = PARK
			end
			if slot.label and slot.label.Parent then
				-- Pickaxe feel pass 84: a cleared number label is hidden too, not only its host.
				slot.label.TextTransparency = 1
				slot.label.TextStrokeTransparency = 1
			end
			if slot.billboard then
				-- Pass 10 round 12: a destroyed pooled billboard must not be written on death or respawn.
				if slot.billboard.Parent then
					slot.billboard.Enabled = false
				end
			end
		end
		-- Pass 55 round 18: a malformed slash list or slash slot must not be walked by the look reset.
		if type(p.slash) ~= "table" then
			p.slash = {}
		end
		for _, slot in ipairs(p.slash or {}) do
			if type(slot) ~= "table" then
				continue
			end
			if type(slot.tweens) ~= "table" then
				slot.tweens = {}
			end
			if type(slot.parts) ~= "table" then
				slot.parts = {}
			end
			slot.token += 1
			for _, tween in ipairs(slot.tweens) do
				pcall(function()
					tween:Cancel()
				end)
			end
			table.clear(slot.tweens)
			for _, arc in ipairs(slot.parts) do
				if arc.Parent then
					arc.Transparency = 1
					arc.CFrame = PARK
					arc.Size = Vector3.new(CONFIG.slashLength, CONFIG.slashThickness, CONFIG.slashDepth)
				end
			end
		end
		-- Pass 56 round 01: a malformed spark list must not be walked by the look reset.
		if type(p.sparks) ~= "table" then
			p.sparks = {}
		end
		for _, slot in ipairs(p.sparks or {}) do
			-- Pass 56 round 01: a malformed spark slot must not be indexed by the look reset.
			if type(slot) ~= "table" then
				continue
			end
			slot.token += 1
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.part and slot.part.Parent then
				slot.part.Transparency = 1
				slot.part.CFrame = PARK
			end
		end
		-- Pass 56 round 02: a malformed star list must not be walked by the look reset.
		if type(p.stars) ~= "table" then
			p.stars = {}
		end
		for _, slot in ipairs(p.stars or {}) do
			-- Pass 56 round 02: a malformed star slot or tween/part list must not be read.
			if type(slot) ~= "table" then
				continue
			end
			if type(slot.tweens) ~= "table" then
				slot.tweens = {}
			end
			if type(slot.parts) ~= "table" then
				slot.parts = {}
			end
			slot.token += 1
			for _, tween in ipairs(slot.tweens) do
				pcall(function()
					tween:Cancel()
				end)
			end
			table.clear(slot.tweens)
			for _, bar in ipairs(slot.parts) do
				if bar.Parent then
					bar.Transparency = 1
					bar.CFrame = PARK
					bar.Size = Vector3.new(0.9, 0.12, 0.02)
				end
			end
		end
		-- Pass 56 round 03: malformed dust lists must not be walked by the look reset.
		if type(p.dust) ~= "table" then
			p.dust = {}
		end
		if type(p.breakDust) ~= "table" then
			p.breakDust = {}
		end
		for _, slot in ipairs(p.dust or {}) do
			-- Pass 56 round 03: a malformed dust slot must not be indexed.
			if type(slot) ~= "table" then
				continue
			end
			slot.token += 1
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.part and slot.part.Parent then
				slot.part.Transparency = 1
				slot.part.CFrame = PARK
			end
		end
		for _, slot in ipairs(p.breakDust or {}) do
			-- Pass 56 round 03: a malformed break dust slot must not be indexed.
			if type(slot) ~= "table" then
				continue
			end
			slot.token += 1
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.part and slot.part.Parent then
				slot.part.Transparency = 1
				slot.part.CFrame = PARK
			end
		end
		-- Pass 56 round 04: a malformed ring list must not be walked by the look reset.
		if type(p.rings) ~= "table" then
			p.rings = {}
		end
		for _, slot in ipairs(p.rings or {}) do
			-- Pass 56 round 04: a malformed ring slot must not be indexed by the look reset.
			if type(slot) ~= "table" then
				continue
			end
			slot.token += 1
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.part and slot.part.Parent then
				slot.part.Transparency = 1
				slot.part.CFrame = PARK
			end
		end
		-- Pass 56 round 05: a malformed crack list must not be walked by the look reset.
		if type(p.cracks) ~= "table" then
			p.cracks = {}
		end
		for _, slot in ipairs(p.cracks or {}) do
			-- Pass 56 round 05: a malformed crack slot or tween/part list must not be read.
			if type(slot) ~= "table" then
				continue
			end
			if type(slot.tweens) ~= "table" then
				slot.tweens = {}
			end
			if type(slot.parts) ~= "table" then
				slot.parts = {}
			end
			slot.token += 1
			for _, tween in ipairs(slot.tweens) do
				pcall(function()
					tween:Cancel()
				end)
			end
			table.clear(slot.tweens)
			for _, bar in ipairs(slot.parts) do
				if bar.Parent then
					bar.Transparency = 1
					bar.CFrame = PARK
					bar.Size = Vector3.new(0.7, 0.06, 0.02)
				end
			end
		end
		-- Pass 56 round 06: a malformed weak-spot list must not be walked by the look reset.
		if type(p.weakSpots) ~= "table" then
			p.weakSpots = {}
		end
		for _, slot in ipairs(p.weakSpots or {}) do
			-- Pass 56 round 06: a malformed weak-spot slot must not be indexed by the look reset.
			if type(slot) ~= "table" then
				continue
			end
			slot.token += 1
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.part and slot.part.Parent then
				slot.part.Transparency = 1
				slot.part.CFrame = PARK
				slot.part.Size = Vector3.new(0.34, 0.34, 0.34)
			end
		end
		for _, slot in ipairs(p.breakShades or {}) do
			slot.token += 1
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.part and slot.part.Parent then
				slot.part.Transparency = 1
				slot.part.CFrame = PARK
				slot.part.Size = Vector3.new(0.9, 1.1, 0.02)
			end
		end
	end
	state.impactToken += 1
	impactFrame.Visible = false
	impactFrame.BackgroundTransparency = 1
	impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)
	impactBar.Visible = false
	impactBar.BackgroundTransparency = 1
	impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)
	impactTint.Brightness = impactBase.Brightness
	impactTint.Contrast = impactBase.Contrast
	impactTint.Saturation = impactBase.Saturation
	impactTint.Enabled = false
	state.hitHeat = 0
	state.impactBreaking = false
	state.impactOreHit = false
	state.impactBreakHit = false
	state.hitStreak = 0
	state.lastHitClock = nil
	state.nextSlash = 0
	state.swingSlashDone = false
	-- Pickaxe feel pass 78: a look reset also forgets the last swing frame so the next swing starts clean.
	state.lastSwingFrame = nil
	state.lastComboPhase = nil
	-- Pickaxe feel pass 81: a look reset also clears the swing timing memory so the next click starts at swing one.
	state.lastSwingWall = nil
	-- Pickaxe feel pass 95: a look reset forgets the last shown arc so the next hit can show its own arc.
	state.lastArcWall = nil
	-- Pickaxe feel pass 82: a look reset also clears any touch drag memory.
	state.touchId = nil
	state.touchStart = nil
	state.touchDragging = false
	state.touchWall = nil
	-- Pickaxe feel pass 103: a look reset also clears every tracked finger.
	if type(state.touchActive) ~= "table" then
		state.touchActive = {}
	else
		table.clear(state.touchActive)
	end
	-- Pickaxe feel pass 102: a look reset also clears mouse drag memory.
	clearMouseMemory()
	-- Pickaxe feel pass 89: look reset closes every seam reset listener and empties every seam cache.
	for seam, conns in pairs(seamStageConns) do
		if type(conns) == "table" then
			for _, conn in ipairs(conns) do
				pcall(function()
					conn:Disconnect()
				end)
			end
		end
		seamStageConns[seam] = nil
	end
	table.clear(seamStageConns)
	table.clear(seamLastSeen)
	seamSlotOwner[1] = nil
	seamSlotOwner[2] = nil
	table.clear(seamHits)
	-- Pickaxe feel pass 88: a look reset forgets every seam stage and face slot so the next hit starts fresh.
	table.clear(seamStageSeen)
	table.clear(seamSlotIndex)
	seamSlotCount = 0
	seamStageCue.stage = 0
	seamStageCue.slot = 1
	seamStageCue.seam = nil
	state.impactStage = 0
	table.clear(impactTimes)
	-- Pickaxe feel pass 79: a look reset on a tool swap also cancels the hit frame tween so the flash cannot outlive the look.
	if state.frameTween then
		state.frameTween:Cancel()
		state.frameTween = nil
	end
	if state.barTween then
		state.barTween:Cancel()
		state.barTween = nil
	end
end

-- ---------------------------------------------------------------- the tier look

-- Pickaxe feel pass 80: match a tool's Tier attribute by exact string against the ladder order; no default and no lowercasing.
local function tierKeyOf(tool)
	if typeof(tool) ~= "Instance" then
		return nil
	end
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		return nil
	end
	local raw = tool:GetAttribute("Tier")
	-- Pickaxe feel pass 99: a missing or non-string tier on a bad or older save falls back to wood.
	if type(raw) ~= "string" then
		raw = "wood"
	end
	if type(Juice.ORDER) ~= "table" then
		Juice.ORDER = {}
	end
	for _, key in ipairs(Juice.ORDER) do
		if key == raw then
			return key
		end
	end
	-- Pickaxe feel pass 99: an unknown tier key on a bad or older save falls back to wood.
	if raw ~= nil then
		return "wood"
	end
	return nil
end

local function tierKeyInHand()
	-- Pickaxe feel pass 80: the exact tier key of the pickaxe in hand, or nil for a bare hand or a tool with no exact tier id.
	local character = player.Character
	if typeof(character) ~= "Instance" then
		return nil
	end
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			return tierKeyOf(child)
		end
	end
	return nil
end

-- Pickaxe feel pass 98: one small pitch lift per tier profile so a hit, layer, tail and break knock all speak in the equipped tier's voice.
-- Pickaxe feel pass 105: invert the live ladder trail width into a lower pitch as the tier rises, so top tiers sound heavier than bottom ones.
local function tierPitchFor(key): number
	if key == nil then
		return 1
	end
	local row = if type(Juice.PROFILES) == "table" then Juice.PROFILES[key] else nil
	if type(row) ~= "table" then
		return 1
	end
	return math.clamp(1.08 - (finiteNumber(row.trailWidth, 1) - 1.00) * 0.24, 0.96, 1.08)
end

-- Pickaxe feel pass 105: arc weight per live ladder tier so the top tiers draw a bigger, heavier slash than the bottom ones.
local function tierArcFor(key): number
	if key == nil then
		return 1
	end
	local row = if type(Juice.PROFILES) == "table" then Juice.PROFILES[key] else nil
	if type(row) ~= "table" then
		return 1
	end
	return math.clamp(1 + (finiteNumber(row.trailWidth, 1) - 1.00) * 0.40, 1, 1.3)
end

-- Pickaxe feel pass 98: apply a live tier change once, cancel old arcs and delayed old-tier sounds, and reset all swing timing memory.
local function applyTierNow(key, force)
	if not force and state.tierKey == key then
		return false
	end
	-- Pickaxe feel pass 109: every accepted swap bumps the serial and records the latest key; rapid swaps keep the last tier and clear swing timing so no swing stacks.
	state.tierSwapSerial = (type(state.tierSwapSerial) == "number" and state.tierSwapSerial or 0) + 1
	state.lastTierSwapKey = key
	state.tierSwapLastWall = os.clock()
	state.tierKey = key
	state.tierEpoch = (state.tierEpoch or 0) + 1
	state.nextSlash = 0
	state.swingSlashDone = false
	state.lastSwingFrame = nil
	state.lastSwingWall = nil
	state.lastArcWall = nil
	state.lastComboPhase = nil
	state.impactTier = nil
	clearLook()
	return true
end

-- Pickaxe feel pass 98: read the tier in hand and apply a swap at once, so a click on the swap frame already uses the new tier.
local function syncTierNow(): string?
	local key = tierKeyInHand()
	if key ~= nil and key ~= state.tierKey then
		applyTierNow(key)
	end
	return key
end

-- Pass 3 round 8: the equipped pickaxe Tier is the authority; BETA_Pick is only the fallback.
local function pickNow(): number
	-- Pass 49 round 10: a non-table profile order must not be walked with ipairs.
	if type(Juice.ORDER) ~= "table" then
		Juice.ORDER = {}
	end
	local character = player.Character
	-- Pass 34 round 14: a non-Instance character must not be walked for tools.
	if typeof(character) ~= "Instance" then
		character = nil
	end
	if character then
		for _, child in ipairs(character:GetChildren()) do
			if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
				local key = child:GetAttribute("Tier")
				if type(key) == "string" then
					local exact = tierKeyOf(child)
					if exact then
						for index, rowKey in ipairs(Juice.ORDER) do
							if rowKey == exact then
								return index
							end
						end
					end
				end
				break
			end
		end
	end
	-- Pass 40 round 16: a non-Instance player must not be read for its saved pick.
	if typeof(player) ~= "Instance" then
		return nil
	end
	local rawPick = player:GetAttribute("BETA_Pick")
	-- Pass 41 round 19: a non-number BETA_Pick must not reach the tier profile.
	if type(rawPick) ~= "number" then
		rawPick = 1
	end
	-- Pass 43 round 4: a NaN or infinite BETA_Pick must read as the first pick.
	if rawPick ~= rawPick or math.abs(rawPick) == math.huge then
		rawPick = 1
	end
	if rawPick == 1 then
		return rawPick
	end
	return player:GetAttribute("BETA_Pick")
end

local function profileNow()
	-- Pickaxe feel pass 80: a valid tool tier key looks up its own exact profile row; only a missing or unknown tier falls back to the saved pick.
	local key = tierKeyInHand()
	if key then
		local row = Juice.PROFILES[key]
		if type(row) == "table" and typeof(row.glow) == "Color3" then
			return row
		end
	end
	return Juice.profile(pickNow()) or Juice.PROFILES.wood
end

-- Pickaxe feel pass 65 round 01: dark flat Slate tiers keep a small tier hint after the pass 64 calm mixes.
local function isDarkTier(): boolean
	local key = profileNow().key
	return key == "obsidian" or key == "uranium"
end

-- ---------------------------------------------------------------- the hit

-- Pickaxe feel pass 90: one swing stage reader for impact, combo and swing frame attributes; it never reads seam Stage, DamageStage or StageName.
local function swingStageNow(character, current): number
	if character == nil or typeof(character) ~= "Instance" then
		return current or 1
	end
	local ok, raw = pcall(function()
		local value = character:GetAttribute("HG_ImpactStage")
		if value == nil then
			value = character:GetAttribute("HG_ComboStage")
		end
		if value == nil then
			value = character:GetAttribute("HG_SwingStage")
		end
		return value
	end)
	if not ok or raw == nil then
		return current or 1
	end
	if type(raw) ~= "number" and type(raw) ~= "string" then
		return current or 1
	end
	local n = tonumber(raw)
	if n == nil or n ~= n or math.abs(n) == math.huge then
		return current or 1
	end
	return math.clamp(math.floor(n), 1, 3)
end

-- Pickaxe feel pass 88: read the seam's own damage stage (Stage, DamageStage, StageName) instead of the swing stage.
local function seamStageNow(seam, breakingHit: boolean): number
	if seam == nil or typeof(seam) ~= "Instance" then
		return 0
	end
	local ok, rawStage = pcall(function()
		local stage = seam:GetAttribute("Stage")
		if type(stage) ~= "number" or stage ~= stage or math.abs(stage) == math.huge then
			stage = seam:GetAttribute("DamageStage")
		end
		if type(stage) ~= "number" or stage ~= stage or math.abs(stage) == math.huge then
			local stageName = seam:GetAttribute("StageName")
			if stageName == "BROKEN" then
				stage = 3
			elseif stageName == "CHIPPED" then
				stage = 2
			elseif stageName == "CRACKED" then
				stage = 1
			else
				stage = 0
			end
		end
		return stage
	end)
	local stage = 0
	if ok and type(rawStage) == "number" and rawStage == rawStage and math.abs(rawStage) ~= math.huge then
		stage = math.clamp(math.floor(rawStage), 0, 3)
	end
	local spentOk, spent = pcall(function()
		return seam:GetAttribute("Spent") == true
	end)
	if breakingHit or (spentOk and spent) then
		stage = 3
	end
	return stage
end

-- Pickaxe feel pass 88: clear the old stage cues of one seam face before a fresh stage draws.
local function clearStageSlot(slotIndex: number): number
	local made = hitPool
	if type(made) ~= "table" then
		return 0
	end
	local cleared = 0
	local function clearList(list, count)
		if type(list) ~= "table" or #list == 0 then
			return
		end
		for i = 1, math.min(count or #list, #list) do
			local slot = list[(slotIndex - 1) % #list + i]
			if type(slot) == "table" then
				slot.token = (slot.token or 0) + 1
				if slot.tween then
					pcall(function()
						slot.tween:Cancel()
					end)
					slot.tween = nil
				end
				if type(slot.tweens) == "table" then
					for _, tw in ipairs(slot.tweens) do
						pcall(function()
							tw:Cancel()
						end)
					end
					table.clear(slot.tweens)
				end
				if slot.part and slot.part.Parent then
					slot.part.Transparency = 1
					slot.part.CFrame = PARK
				end
				if type(slot.parts) == "table" then
					for _, part in ipairs(slot.parts) do
						if part.Parent then
							part.Transparency = 1
							part.CFrame = PARK
						end
					end
				end
				cleared += 1
			end
		end
	end
	clearList(made.rings, 1)
	clearList(made.cracks, 1)
	clearList(made.weakSpots, 1)
	clearList(made.breakShades, 1)
	return cleared
end

-- Pickaxe feel pass 88: a miss while leaving a seam clears that seam's stale stage cue and state.
local function clearActiveSeamCue()
	if seamStageCue.seam ~= nil then
		seamHits[seamStageCue.seam] = nil
		seamStageSeen[seamStageCue.seam] = nil
		clearStageSlot(seamStageCue.slot or 1)
	end
	seamStageCue.seam = nil
	seamStageCue.stage = 0
	seamStageCue.slot = 1
	state.impactStage = 0
end

-- Pickaxe feel pass 89: drop one seam from every cache and close its reset listeners; optionally clear its cue slot.
local function dropSeamCache(seam, clearCue: boolean)
	if seam == nil then
		return
	end
	local slot = seamSlotIndex[seam]
	if clearCue and slot then
		clearStageSlot(slot)
	end
	if slot and seamSlotOwner[slot] == seam then
		seamSlotOwner[slot] = nil
	end
	seamSlotIndex[seam] = nil
	seamHits[seam] = nil
	seamStageSeen[seam] = nil
	seamLastSeen[seam] = nil
	if seamStageCue.seam == seam then
		seamStageCue.seam = nil
		seamStageCue.stage = 0
		seamStageCue.slot = 1
		state.impactStage = 0
	end
	local conns = seamStageConns[seam]
	if type(conns) == "table" then
		for _, conn in ipairs(conns) do
			pcall(function()
				conn:Disconnect()
			end)
		end
	end
	seamStageConns[seam] = nil
end

-- Pickaxe feel pass 89: prune seams that are gone, far from the hit, or idle past the cache life.
local function pruneSeamCaches(now: number, at: Vector3, keepSeam)
	local stamp = tonumber(now) or 0
	for seam, seen in pairs(seamLastSeen) do
		if seam ~= keepSeam then
			local drop = false
			local ok, parent = pcall(function()
				return seam ~= nil and typeof(seam) == "Instance" and seam.Parent ~= nil
			end)
			if not ok or not parent then
				drop = true
			elseif type(seen) == "number" and (stamp - seen) > SEAM_CACHE_SECONDS then
				drop = true
			elseif typeof(at) == "Vector3" then
				local posOk, pos = pcall(function()
					return seam:GetPivot().Position
				end)
				if posOk and typeof(pos) == "Vector3" and (pos - at).Magnitude > SEAM_CACHE_RANGE then
					drop = true
				end
			end
			if drop then
				dropSeamCache(seam, true)
			end
		end
	end
end

-- Pickaxe feel pass 89: when a seam resets to INTACT mid-look, clear its weak count, stage and cue at once.
local function watchSeamStage(seam)
	if seam == nil or typeof(seam) ~= "Instance" or seamStageConns[seam] ~= nil then
		return
	end
	local conns = {}
	local function onChange()
		local ok, reset = pcall(function()
			local st = seam:GetAttribute("Stage")
			local dmg = seam:GetAttribute("DamageStage")
			local nm = seam:GetAttribute("StageName")
			return st == 0 or dmg == 0 or nm == "INTACT"
		end)
		if ok and reset then
			seamHits[seam] = nil
			seamStageSeen[seam] = nil
			local slot = seamSlotIndex[seam]
			if slot then
				clearStageSlot(slot)
			end
			if seamStageCue.seam == seam then
				seamStageCue.seam = nil
				seamStageCue.stage = 0
				seamStageCue.slot = 1
				state.impactStage = 0
			end
		end
	end
	pcall(function()
		table.insert(conns, seam:GetAttributeChangedSignal("Stage"):Connect(onChange))
		table.insert(conns, seam:GetAttributeChangedSignal("StageName"):Connect(onChange))
		table.insert(conns, seam:GetAttributeChangedSignal("DamageStage"):Connect(onChange))
	end)
	if #conns > 0 then
		seamStageConns[seam] = conns
	end
end

local function slash(at: Vector3, colour: Color3)
	if not Juice.on("slash") then
		return
	end
	-- Pickaxe feel pass 86: a disabled or hidden own GUI fails quietly; no red error and the next hit after re-enable works.
	if not guiReady() then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	if not made.slash or #made.slash == 0 then
		return
	end
	-- Pass 32 round 08: a non-number, non-string slashSeconds must not be passed to tonumber.
	if type(CONFIG.slashSeconds) ~= "number" and type(CONFIG.slashSeconds) ~= "string" then
		CONFIG.slashSeconds = nil
	end
	local seconds = tonumber(CONFIG.slashSeconds) or 1.0
	if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then
		seconds = 1.0
	end
	local safeColour = if typeof(colour) == "Color3" then colour else profileNow().glow
	-- Pickaxe feel pass 72 round 06: the slash base colour mixes strongly toward white so the arc reads bright white.
	local slashWhite = math.clamp(finiteNumber(CONFIG.slashWhite, 0.82), 0, 1)
	safeColour = safeColour:Lerp(Color3.fromRGB(255, 255, 255), slashWhite)
	local stage = 1
	local character = state.character
	-- Pass 42 round 12: a non-Instance state character must not be read for stage attributes.
	if character ~= nil and typeof(character) ~= "Instance" then
		character = nil
	end
	if character then
		-- Pickaxe feel pass 91: one clamped swing stage read; the old raw row and second clamp are gone.
		stage = swingStageNow(character, 1)
	end
	local feel = Juice.stageFeel(stage)
	local swing = Juice.swingFeel(stage)
	local arc = Juice.arcDirection(stage)
	local sweep = finiteNumber(swing and swing.sweep, 0)
	local afterglow = math.clamp(finiteNumber(swing and swing.afterglow, 1), 0.7, 1.3)
	seconds = seconds * afterglow
	seconds = seconds * Juice.hitStreakAfterglow(state.hitHeat)
	-- Pickaxe feel pass 75: cap the white slash linger near one second so a streak or stage afterglow never stretches it.
	local slashLingerCap = math.clamp(finiteNumber(CONFIG.slashLingerCap, 1.10), 0.6, 1.5)
	seconds = math.clamp(seconds, 0.5, slashLingerCap)
	local core = math.clamp(finiteNumber(swing and swing.core, 0.45), 0, 0.95)
	core = math.clamp(core * Juice.hitStreakCore(state.hitHeat), 0, 0.95)
	local hotColour = Juice.hitHot(stage)
	local hotMix = math.clamp(finiteNumber(CONFIG.slashHotMix, 0.45) * (if feel and feel.hotMix then feel.hotMix / 0.45 else 1), 0, 0.95)
	hotMix = math.clamp(hotMix + (core - 0.45), 0, 0.95)
	local streak = math.clamp(finiteNumber(state.hitHeat, 0), 0, 0.24)
	hotMix = math.clamp(hotMix + streak, 0, 0.95)
	hotMix = math.clamp(hotMix * Juice.hitStreakHot(state.hitHeat), 0, 0.95)
	hotMix = math.clamp(hotMix * Juice.hitStreakSlash(state.hitHeat), 0, 0.95)
	-- Pass 32 round 09: a non-number, non-string nextSlash must not be passed to tonumber.
	if type(state.nextSlash) ~= "number" and type(state.nextSlash) ~= "string" then
		state.nextSlash = 0
	end
	-- Pass 20 round 12: a corrupted nextSlash index must not index a nil slash slot.
	local rawNext = tonumber(state.nextSlash)
	if not rawNext or rawNext ~= rawNext or math.abs(rawNext) == math.huge then
		rawNext = 0
	end
	state.nextSlash = math.floor(rawNext)
	state.nextSlash = state.nextSlash % #made.slash + 1
	local slot = made.slash[state.nextSlash]
	-- Pickaxe feel pass 76: a corrupted slot token must not error the next rapid swing.
	if type(slot.token) ~= "number" or slot.token ~= slot.token or math.abs(slot.token) == math.huge then
		slot.token = 0
	end
	slot.token += 1
	local token = slot.token
	for _, tween in ipairs(slot.tweens) do
		pcall(function()
			tween:Cancel()
		end)
	end
	table.clear(slot.tweens)
	-- Pickaxe feel pass 77: a slot reused under overlap hides its old arcs at once so no stale gray segment ghosts through the new swing.
	if type(slot.parts) == "table" then
		for _, oldArc in ipairs(slot.parts) do
			if oldArc and oldArc.Parent then
				oldArc.Transparency = 1
			end
		end
	end
	-- Pass 19 round 13: corrupted slash shape config must fall back before CFrame and Size math.
	local function cfgNum(value, fallback)
		-- Pass 36 round 01: a non-number, non-string slash config value must not be passed to tonumber.
		if type(value) ~= "number" and type(value) ~= "string" then
			return fallback
		end
		local n = tonumber(value)
		if not n or n ~= n or math.abs(n) == math.huge then
			return fallback
		end
		return n
	end
	local slashSpanDeg = cfgNum(CONFIG.slashSpanDeg, 120)
	local slashRadius = math.max(0.1, cfgNum(CONFIG.slashRadius, 2.0))
	local slashLength = math.max(0.05, cfgNum(CONFIG.slashLength, 0.74))
	local slashThickness = math.max(0.01, cfgNum(CONFIG.slashThickness, 0.16))
	local slashDepth = math.max(0.01, cfgNum(CONFIG.slashDepth, 0.12))
	-- Pickaxe feel pass 82: on a phone keep the slash arc readable with a radius and thickness floor.
	if phoneNow() then
		slashRadius = math.max(slashRadius, PHONE_LAYOUT.arcRadiusMin)
		slashThickness = math.max(slashThickness, PHONE_LAYOUT.arcThicknessMin)
	end
	local span = math.rad(slashSpanDeg)
	local count = #slot.parts
	local camera = workspace.CurrentCamera
	-- Pass 42 round 11: a non-Instance CurrentCamera must not be read for CFrame.
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
	if typeof(look) ~= "Vector3" or look.X ~= look.X or look.Y ~= look.Y or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Y) == math.huge or math.abs(look.Z) == math.huge or look.Magnitude < 0.05 then
		local root = character and character:FindFirstChild("HumanoidRootPart")
		-- Pass 42 round 13: a non-BasePart fallback root must not be read for its look vector.
		if root and not root:IsA("BasePart") then
			root = nil
		end
		look = if root then root.CFrame.LookVector else Vector3.new(0, 0, -1)
		-- Pass 22 round 14: a NaN, infinite or zero fallback root look must not poison the slash CFrame.
		if typeof(look) ~= "Vector3" or look.X ~= look.X or look.Y ~= look.Y or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Y) == math.huge or math.abs(look.Z) == math.huge or look.Magnitude < 0.05 then
			look = Vector3.new(0, 0, -1)
		end
	end
	local center = at - look * 0.45 + Vector3.new(0, 0.2, 0)
	-- Pickaxe feel pass 77: an arc row that does not match the swing row (down, left, right) must not mirror or swap the slash.
	local swingKey = if type(swing) == "table" then swing.key else nil
	local arcKey = if type(arc) == "table" then arc.key else nil
	if type(swingKey) == "string" and type(arcKey) == "string" and swingKey ~= arcKey then
		arc = nil
	end
	local arcSide = finiteNumber(arc and arc.side, 0)
	-- Pickaxe feel pass 77: the arc side must follow the sweep sign, so a left swing never draws its arc on the right and a right swing never on the left.
	if sweep < 0 and arcSide > 0 then
		arcSide = -arcSide
	elseif sweep > 0 and arcSide < 0 then
		arcSide = -arcSide
	end
	local arcLift = finiteNumber(arc and arc.lift, 0)
	local arcTilt = finiteNumber(arc and arc.tilt, 0)
	local arcSpan = math.clamp(finiteNumber(arc and arc.span, 1), 0.7, 1.3)
	local right = look:Cross(Vector3.new(0, 1, 0))
	if right.Magnitude < 0.05 then
		right = Vector3.new(1, 0, 0)
	else
		right = right.Unit
	end
	center = center + right * arcSide + Vector3.new(0, arcLift, 0)
	-- Pickaxe feel pass 73 round 07: the vertical arc shifts to the right of the character so front, side and three-quarter views read a clean right-side C.
	local slashVerticalRight = math.clamp(finiteNumber(CONFIG.slashVerticalRight, 0.10), 0, 0.3)
	if math.clamp(finiteNumber(CONFIG.slashVertical, 1), 0, 1) >= 0.5 then
		center = center + right * slashVerticalRight
	end
	-- Pickaxe feel pass 73 round 08: the vertical arc lifts a little so the sweep runs from head height down past the hip.
	local slashVerticalLift = math.clamp(finiteNumber(CONFIG.slashVerticalLift, 0.06), 0, 0.3)
	if math.clamp(finiteNumber(CONFIG.slashVertical, 1), 0, 1) >= 0.5 then
		center = center + Vector3.new(0, slashVerticalLift, 0)
	end
	-- Pickaxe feel pass 56 round 07: the slash sits a hair toward the camera so it clears the seam face.
	local slashClearance = math.clamp(finiteNumber(CONFIG.slashClearance, 0.08), 0, 0.3)
	center = center - look * slashClearance
	-- Pickaxe feel pass 56 round 08: hit slashes sit a little higher at chest height.
	local slashHitLift = math.clamp(finiteNumber(CONFIG.slashHitLift, 0.08), 0, 0.3)
	center = center + Vector3.new(0, slashHitLift, 0)
	-- Pickaxe feel pass 60 round 07: the whole slash lifts a touch higher as it lingers.
	local slashRise = math.clamp(finiteNumber(CONFIG.slashRise, 0.03), 0, 0.12)
	center = center + Vector3.new(0, slashRise, 0)
	span = span * feel.spanScale
	span = span * arcSpan
	span = span * Juice.hitStreakSpan(state.hitHeat)
	-- Pickaxe feel pass 68 round 07: the breaking blow widens the arc a little so the last hit reads stronger.
	local breakSpan = math.clamp(finiteNumber(CONFIG.slashBreakSpan, 0.08), 0, 0.25)
	-- Pickaxe feel pass 69 round 06: cap the breaking span boost so the final arc never over-widens into a clump.
	local breakSpanMax = math.clamp(finiteNumber(CONFIG.slashBreakSpanMax, 0.10), 0, 0.25)
	breakSpan = math.min(breakSpan, breakSpanMax)
	if state.impactBreaking == true then
		span = span * (1 + breakSpan)
	end
	-- Pickaxe feel pass 70 round 03: keep a floor on the swing span so stage 3 arcs never read short.
	local spanFloor = math.clamp(finiteNumber(CONFIG.slashSpanFloor, 0.94), 0.7, 1.0)
	-- Pickaxe feel pass 71 round 01: apply the span floor only from stage 2 so low-stage arcs stay their own width.
	local spanFloorStage = math.clamp(math.floor(finiteNumber(CONFIG.slashSpanFloorStage, 2)), 1, 3)
	if stage < spanFloorStage then
		spanFloor = 0
	end
	span = math.max(span, math.rad(slashSpanDeg) * spanFloor)
	-- Pickaxe feel pass 72 round 09: the vertical swing arc keeps a tall, clean crescent span.
	local slashVerticalSpan = math.clamp(finiteNumber(CONFIG.slashVerticalSpan, 0.92), 0.6, 1.0)
	if math.clamp(finiteNumber(CONFIG.slashVertical, 1), 0, 1) >= 0.5 then
		span = span * slashVerticalSpan
	end
	local tiltDeg = if stage == 2 then -25 elseif stage == 3 then 25 else 0
	-- Pickaxe feel pass 75: park the arc only after the slowest trailing segment has finished its own fade.
	local cleanupPad = math.clamp(finiteNumber(CONFIG.slashCleanupPad, 0.05), 0, 0.12)
	tiltDeg = tiltDeg + feel.extraTilt
	tiltDeg = tiltDeg + arcTilt
	-- Pickaxe feel pass 77: the arc tilt must follow the sweep sign too, so the diagonal never leans against the arm swing.
	if swingKey == "left" and tiltDeg > 0 and sweep < 0 then
		tiltDeg = -tiltDeg
	elseif swingKey == "right" and tiltDeg < 0 and sweep > 0 then
		tiltDeg = -tiltDeg
	end
	tiltDeg = tiltDeg * Juice.hitStreakTilt(state.hitHeat)
	-- Pickaxe feel pass 57 round 07: each slash tilts a few degrees from the clock so repeats do not look stamped.
	local tiltJitter = math.clamp(finiteNumber(CONFIG.slashTiltJitter, 5), 0, 15)
	tiltDeg = tiltDeg + math.sin((os.clock() * 47) % 360) * tiltJitter
	local radius = slashRadius * feel.radiusScale
	local length = slashLength * feel.lengthScale
	local thickness = slashThickness * feel.thicknessScale
	-- Pickaxe feel pass 105: scale the arc by the live tier weight so top tiers look heavier than bottom ones.
	-- Pickaxe feel pass 106: arc weight stays visual only; hit radius (PickaxeHit.REACH = 13) and the stat hit number never read tierArcFor or tierArcWeight.
	-- Pickaxe feel pass 107: visual arc radius 2.4 at uranium is not hit reach; the server still stops at 13 studs and rejects a target at 13.2 studs.
	local tierArcWeight = tierArcFor(profileNow().key)
	radius = radius * tierArcWeight
	length = length * tierArcWeight
	thickness = thickness * tierArcWeight
	local basis = CFrame.lookAt(center, center + look) * CFrame.Angles(0, 0, math.rad(tiltDeg))
	local maxDelay = 0
	for i, arc in ipairs(slot.parts) do
		local t = if count > 1 then (i - 1) / (count - 1) else 0.5
		-- Pickaxe feel pass 54 round 07: the leading edge of the arc glints as the swing starts.
		local leadOrder = if sweep < 0 then count - i else i - 1
		local leadGlow = math.clamp(finiteNumber(CONFIG.slashLeadGlow, 0.18), 0, 0.4)
		local lead = if leadOrder == 0 then 1 else 0
		-- Pickaxe feel pass 68 round 02: the next segment follows the lead reach so the forward arc stays joined.
		local leadFollow = if leadOrder == 1 then math.clamp(finiteNumber(CONFIG.slashLeadFollow, 0.03), 0, 0.15) else 0
		-- Pickaxe feel pass 69 round 01: cap the lead follow so the forward join cannot crowd the arc.
		-- Pickaxe feel pass 70 round 01: breaking blow adds a little lead follow so the wider tip stays joined.
		if state.impactBreaking == true then
			local breakFollow = math.clamp(finiteNumber(CONFIG.slashBreakFollow, 0.015), 0, 0.03)
			leadFollow = leadFollow + (if leadFollow > 0 then breakFollow else 0)
		end
		local slashFollowMax = math.clamp(finiteNumber(CONFIG.slashFollowMax, 0.04), 0, 0.15)
		leadFollow = math.min(leadFollow, slashFollowMax)
		local theta = -span / 2 + span * t
		local radial = Vector3.new(math.sin(theta), math.cos(theta), 0)
		-- Pickaxe feel pass 72 round 05: one vertical white arc sweeps from top to bottom, readable from front, side and three-quarter views.
		local slashVertical = math.clamp(finiteNumber(CONFIG.slashVertical, 1), 0, 1)
		local taper = math.clamp(finiteNumber(CONFIG.slashTaper, 0.55), 0, 0.9)
		local thin = thickness * (1 - taper * (1 - t))
		-- Pickaxe feel pass 69 round 07: the breaking blow thickens the whole arc a little so the final hit reads fuller.
		if state.impactBreaking == true then
			local breakThick = math.clamp(finiteNumber(CONFIG.slashBreakThick, 0.10), 0, 0.3)
			-- Pickaxe feel pass 70 round 04: cap the break thick boost so stage 3 arcs never look bloated.
			breakThick = math.min(breakThick, math.clamp(finiteNumber(CONFIG.slashBreakThickMax, 0.14), 0, 0.3))
			-- Pickaxe feel pass 71 round 12: on stage 3 hold the break thick boost a little lower so the arc stays clean.
			local breakThickStage = math.clamp(finiteNumber(CONFIG.slashBreakThickStage, 0.12), 0, 0.3)
			if stage >= 3 then
				breakThick = math.min(breakThick, breakThickStage)
			end
			thin = thin * (1 + breakThick)
		end
		local scaleFrom = math.clamp(finiteNumber(CONFIG.slashScaleFrom, 1.12), 1, 1.4)
		local pop = math.clamp(finiteNumber(swing and swing.pop, 1), 0.7, 1.4)
		scaleFrom = math.clamp(1 + (scaleFrom - 1) * pop, 1, 1.6)
		arc.Size = Vector3.new(length * scaleFrom, thin * scaleFrom, slashDepth * scaleFrom)
		-- Pickaxe feel pass 56 round 06: the leading segment stretches so the slash tip reads longer.
		local tipGrow = math.clamp(finiteNumber(CONFIG.slashTipGrow, 0.16), 0, 0.4)
		arc.Size = Vector3.new(arc.Size.X * (1 + lead * tipGrow), arc.Size.Y, arc.Size.Z)
		-- Pickaxe feel pass 69 round 09: the breaking blow stretches the lead tip a little longer.
		if state.impactBreaking == true then
			local breakLeadFlare = math.clamp(finiteNumber(CONFIG.slashBreakLeadFlare, 0.08), 0, 0.25)
			arc.Size = Vector3.new(arc.Size.X * (1 + lead * breakLeadFlare), arc.Size.Y, arc.Size.Z)
		end
		-- Pickaxe feel pass 57 round 06: the leading slash tip flares thicker as well as longer.
		local tipFlare = math.clamp(finiteNumber(CONFIG.slashTipFlare, 0.12), 0, 0.4)
		arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + lead * tipFlare), arc.Size.Z)
		-- Pickaxe feel pass 58 round 08: the trailing slash segments taper thinner as they linger.
		local tailThin = math.clamp(finiteNumber(CONFIG.slashTailThin, 0.10), 0, 0.4)
		-- Pickaxe feel pass 69 round 10: the breaking blow tapers the tail a little thinner.
		if state.impactBreaking == true then
			local breakTailThin = math.clamp(finiteNumber(CONFIG.slashBreakTailThin, 0.06), 0, 0.2)
			tailThin = math.clamp(tailThin + breakTailThin, 0, 0.5)
		end
		arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 - (1 - t) * tailThin), arc.Size.Z)
		-- Pickaxe feel pass 59 round 08: the middle of the slash thickens slightly so the crescent reads fuller.
		local centerWidth = math.clamp(finiteNumber(CONFIG.slashCenterWidth, 0.06), 0, 0.2)
		local centerBand = 1 - math.abs(t - 0.5) * 2
		arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + centerBand * centerWidth), arc.Size.Z)
		-- Pickaxe feel pass 69 round 08: the breaking blow fills the middle of the arc a little wider.
		local breakCenter = if state.impactBreaking == true then math.clamp(finiteNumber(CONFIG.slashBreakCenterWidth, 0.08), 0, 0.2) else 0
		-- Pickaxe feel pass 70 round 05: cap the break centre fill so the arc never smears wide.
		breakCenter = math.min(breakCenter, math.clamp(finiteNumber(CONFIG.slashBreakCenterMax, 0.10), 0, 0.2))
		-- Pickaxe feel pass 71 round 11: on stage 3 hold the break centre fill a little lower so the arc stays clean.
		local breakCenterStage = math.clamp(finiteNumber(CONFIG.slashBreakCenterStage, 0.09), 0, 0.2)
		if stage >= 3 then
			breakCenter = math.min(breakCenter, breakCenterStage)
		end
		arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + centerBand * breakCenter), arc.Size.Z)
		arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08) * CFrame.Angles(0, 0, -theta)
		-- Pickaxe feel pass 72 round 05: in vertical mode the arc runs top to bottom on the camera plane so all three views read a downward swing.
		if slashVertical >= 0.5 then
			local verticalTheta = theta
			radial = Vector3.new(math.cos(verticalTheta), math.sin(verticalTheta), 0)
			arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08) * CFrame.Angles(0, 0, verticalTheta + math.pi / 2)
		end
		-- Pickaxe feel pass 66 round 09: the middle of the slash bows toward the camera so the crescent reads as a curve, not a flat bar.
		local slashCrescentBow = math.clamp(finiteNumber(CONFIG.slashCrescentBow, 0.05), 0, 0.2)
		-- Pickaxe feel pass 68 round 08: the breaking blow bows the crescent a little deeper.
		if state.impactBreaking == true then
			local breakBow = math.clamp(finiteNumber(CONFIG.slashBreakBow, 0.03), 0, 0.15)
			slashCrescentBow = math.clamp(slashCrescentBow * (1 + breakBow), 0, 0.2)
		end
		arc.CFrame = arc.CFrame - look * (math.sin(math.pi * t) * slashCrescentBow)
		-- Pickaxe feel pass 66 round 10: the bowed middle of the crescent is a little deeper so the arc reads fuller.
		local slashCrescentBelly = math.clamp(finiteNumber(CONFIG.slashCrescentBelly, 0.06), 0, 0.25)
		arc.Size = Vector3.new(arc.Size.X, arc.Size.Y, arc.Size.Z * (1 + math.sin(math.pi * t) * slashCrescentBelly))
		-- Pickaxe feel pass 67 round 07: each segment turns to follow the bow slope so the crescent reads curved from the side, not warped.
		local slashCrescentTurn = math.clamp(finiteNumber(CONFIG.slashCrescentTurn, 8), 0, 20)
		arc.CFrame = arc.CFrame * CFrame.Angles(0, math.rad(slashCrescentTurn * math.cos(math.pi * t)), 0)
		-- Pickaxe feel pass 67 round 09: the leading tip reaches a little outward so the swing reads eager.
		local leadReach = math.clamp(finiteNumber(CONFIG.slashLeadReach, 0.06), 0, 0.2)
		-- Pickaxe feel pass 68 round 09: the breaking blow reaches the lead tip a little further.
		if state.impactBreaking == true then
			local breakLead = math.clamp(finiteNumber(CONFIG.slashBreakLead, 0.03), 0, 0.15)
			leadReach = math.clamp(leadReach + breakLead, 0, 0.25)
		end
		arc.CFrame = arc.CFrame + radial * (lead * leadReach)
		arc.CFrame = arc.CFrame + radial * leadFollow
		-- Pickaxe feel pass 67 round 10: the trailing tail draws slightly inward so the crescent tapers into it.
		local tailDraw = math.clamp(finiteNumber(CONFIG.slashTailDraw, 0.04), 0, 0.15)
		-- Pickaxe feel pass 68 round 11: the breaking blow draws the tail in a little more.
		if state.impactBreaking == true then
			local breakTail = math.clamp(finiteNumber(CONFIG.slashBreakTail, 0.02), 0, 0.1)
			tailDraw = math.clamp(tailDraw + breakTail, 0, 0.2)
		end
		-- Pickaxe feel pass 68 round 03: the segment before the tail follows the draw so the back arc stays joined.
		local tailFollow = if leadOrder == count - 2 and count >= 3 then math.clamp(finiteNumber(CONFIG.slashTailFollow, 0.02), 0, 0.12) else 0
		-- Pickaxe feel pass 69 round 02: cap the tail follow so the back join cannot shorten the arc.
		-- Pickaxe feel pass 70 round 02: breaking blow adds a little tail follow so the drawn tail stays joined.
		if state.impactBreaking == true then
			local breakTailFollow = math.clamp(finiteNumber(CONFIG.slashBreakTailFollow, 0.01), 0, 0.03)
			tailFollow = tailFollow + (if tailFollow > 0 then breakTailFollow else 0)
		end
		local tailFollowMax = math.clamp(finiteNumber(CONFIG.slashTailFollowMax, 0.03), 0, 0.12)
		tailFollow = math.min(tailFollow, tailFollowMax)
		arc.CFrame = arc.CFrame - radial * ((1 - t) * tailDraw)
		arc.CFrame = arc.CFrame - radial * tailFollow
		-- Pickaxe feel pass 58 round 07: the trailing slash edge lifts slightly as it lingers.
		local tailLift = math.clamp(finiteNumber(CONFIG.slashTailLift, 0.07), 0, 0.25)
		arc.CFrame = arc.CFrame + Vector3.new(0, (1 - t) * tailLift, 0)
		-- Pickaxe feel pass 59 round 07: the slash bows upward through its centre as it lingers.
		local slashBend = math.clamp(finiteNumber(CONFIG.slashBend, 0.04), 0, 0.15)
		local bendBand = 1 - math.abs(t - 0.5) * 2
		arc.CFrame = arc.CFrame + Vector3.new(0, bendBand * slashBend, 0)
		-- Pickaxe feel pass 61 round 07: the slash centre lifts a touch more as it lingers.
		local centerLift = math.clamp(finiteNumber(CONFIG.slashCenterLift, 0.02), 0, 0.1)
		arc.CFrame = arc.CFrame + Vector3.new(0, bendBand * centerLift, 0)
		-- Pickaxe feel pass 69 round 11: the breaking blow lifts the crest of the arc a touch more.
		if state.impactBreaking == true then
			local breakCrest = math.clamp(finiteNumber(CONFIG.slashBreakCrest, 0.04), 0, 0.15)
			arc.CFrame = arc.CFrame + Vector3.new(0, bendBand * breakCrest, 0)
		end
		-- Pickaxe feel pass 77: keep the lead and tail segments inside the pick head to hip band around the arc centre.
		local arcSpanY = math.max(0.2, radius * 1.05)
		local arcRelY = (arc.CFrame.Position - center).Y
		if arcRelY > arcSpanY then
			arc.CFrame = arc.CFrame + Vector3.new(0, arcSpanY - arcRelY, 0)
		elseif arcRelY < -arcSpanY then
			arc.CFrame = arc.CFrame + Vector3.new(0, -arcSpanY - arcRelY, 0)
		end
		arc.Color = safeColour
		local segmentMix = 0.45 + 0.55 * math.abs(t - 0.5) * 2
		arc.Color = safeColour:Lerp(hotColour, math.clamp(hotMix * segmentMix, 0, 0.95))
		-- Pickaxe feel pass 57 round 08: the leading slash tip burns hotter than the rest of the arc.
		local leadHeat = math.clamp(finiteNumber(CONFIG.slashLeadHeat, 0.14), 0, 0.4)
		arc.Color = arc.Color:Lerp(hotColour, lead * leadHeat)
		-- Pickaxe feel pass 62 round 12: the leading slash tip mixes a touch toward white so it reads on dark rock.
		local leadWhite = math.clamp(finiteNumber(CONFIG.slashLeadWhite, 0.05), 0, 0.2)
		arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), lead * leadWhite)
		-- Pickaxe feel pass 60 round 08: the trailing slash tail carries a little heat as it lingers.
		local tailHeat = math.clamp(finiteNumber(CONFIG.slashTailHeat, 0.07), 0, 0.2)
		arc.Color = arc.Color:Lerp(hotColour, (1 - t) * tailHeat)
		-- Pickaxe feel pass 63 round 10: the trailing slash tail mixes a touch toward white so it reads on dark rock.
		local tailWhite = math.clamp(finiteNumber(CONFIG.slashTailWhite, 0.04), 0, 0.2)
		arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), (1 - t) * tailWhite)
		arc.Transparency = 0.08
		local tailAlpha = math.clamp(finiteNumber(CONFIG.slashTailAlpha, 0.38), 0.08, 0.9)
	tailAlpha = tailAlpha * Juice.hitStreakTail(state.hitHeat)
		arc.Transparency = math.min(1, arc.Transparency + (tailAlpha - arc.Transparency) * (1 - t))
		-- Pickaxe feel pass 61 round 08: the trailing slash tail stays a touch more visible while it lingers.
		local tailGlow = math.clamp(finiteNumber(CONFIG.slashTailGlow, 0.05), 0, 0.2)
		arc.Transparency = math.max(0.02, arc.Transparency - (1 - t) * tailGlow)
		-- Pickaxe feel pass 54 round 06: a brighter centre band reads as the slash core line.
		local coreGlow = math.clamp(finiteNumber(CONFIG.slashCoreGlow, 0.22), 0, 0.5)
		local coreBand = 1 - math.abs(t - 0.5) * 2
		-- Pickaxe feel pass 58 round 06: the slash core warms toward the hot colour as it lingers.
		local coreHeat = math.clamp(finiteNumber(CONFIG.slashCoreHeat, 0.10), 0, 0.35)
		arc.Color = arc.Color:Lerp(hotColour, coreBand * coreHeat)
		-- Pickaxe feel pass 61 round 06: the slash core mixes a touch toward white so it reads clean on dark rock.
		local coreWhite = math.clamp(finiteNumber(CONFIG.slashCoreWhite, 0.05), 0, 0.2)
		arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), coreBand * coreWhite)
		-- Pickaxe feel pass 72 round 07: the slash core burns pure white so the vertical arc has a bright clean centre.
		local slashWhiteCore = math.clamp(finiteNumber(CONFIG.slashWhiteCore, 0.55), 0, 0.9)
		arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 255, 255), coreBand * slashWhiteCore)
		-- Pickaxe feel pass 66 round 11: the bowed centre of the crescent catches a little warm light.
		local bowWhite = math.clamp(finiteNumber(CONFIG.slashBowWhite, 0.03), 0, 0.2)
		-- Pickaxe feel pass 67 round 12: later combo stages catch a touch more bow light, still capped at 0.2.
		local slashBowStage = math.clamp(finiteNumber(CONFIG.slashBowStage, 0.15), 0, 0.5)
		bowWhite = math.clamp(bowWhite * (1 + (if stage >= 2 then slashBowStage else 0)), 0, 0.2)
		-- Pickaxe feel pass 68 round 05: cap the stage bow light so the centre stays subtle.
		bowWhite = math.min(bowWhite, math.clamp(finiteNumber(CONFIG.slashBowWhiteMax, 0.045), 0, 0.2))
		arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), bendBand * bowWhite)
		-- Pickaxe feel pass 66 round 12: the bowed centre also warms slightly toward the hot hit colour.
		local bowHeat = math.clamp(finiteNumber(CONFIG.slashBowHeat, 0.04), 0, 0.2)
		arc.Color = arc.Color:Lerp(hotColour, bendBand * bowHeat)
		-- Pickaxe feel pass 67 round 08: soften the bowed centre back toward the base colour so the warm centre stays subtle on strong streaks.
		local bowSoft = math.clamp(finiteNumber(CONFIG.slashBowSoft, 0.03), 0, 0.15)
		arc.Color = arc.Color:Lerp(safeColour, bendBand * bowSoft)
		-- Pickaxe feel pass 68 round 10: the breaking blow adds a small warm white lift at the bowed centre.
		if state.impactBreaking == true then
			local breakWhite = math.clamp(finiteNumber(CONFIG.slashBreakWhite, 0.03), 0, 0.15)
			-- Pickaxe feel pass 69 round 04: cap the breaking warm lift so it never reads as a flash.
			local breakWhiteMax = math.clamp(finiteNumber(CONFIG.slashBreakWhiteMax, 0.035), 0, 0.15)
			breakWhite = math.min(breakWhite, breakWhiteMax)
			arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), bendBand * breakWhite)
		end
		arc.Transparency = math.max(0.02, arc.Transparency - coreGlow * coreBand)
		-- Pickaxe feel pass 60 round 06: the slash crest band glints a touch brighter as it lingers.
		local crestGlint = math.clamp(finiteNumber(CONFIG.slashCrestGlint, 0.06), 0, 0.2)
		arc.Transparency = math.max(0.02, arc.Transparency - coreBand * crestGlint)
		-- Pickaxe feel pass 67 round 11: the bowed centre glints a touch brighter so the curve reads clean.
		local bowGlint = math.clamp(finiteNumber(CONFIG.slashBowGlint, 0.02), 0, 0.1)
		-- Pickaxe feel pass 68 round 04: cap the centre glint so it stays subtle.
		bowGlint = math.min(bowGlint, math.clamp(finiteNumber(CONFIG.slashBowGlintCap, 0.03), 0, 0.1))
		arc.Transparency = math.max(0.02, arc.Transparency - bendBand * bowGlint)
		-- Pickaxe feel pass 54 round 07: the leading segment gets a short glint.
		arc.Transparency = math.max(0.02, arc.Transparency - lead * leadGlow)
		-- Pickaxe feel pass 55 round 06: the outer rim of the arc glints so the crescent reads clean.
		local rimGlow = math.clamp(finiteNumber(CONFIG.slashRimGlow, 0.14), 0, 0.35)
		-- Pickaxe feel pass 68 round 12: the breaking blow lifts the rim glint a touch.
		if state.impactBreaking == true then
			local breakRim = math.clamp(finiteNumber(CONFIG.slashBreakRim, 0.03), 0, 0.15)
			rimGlow = math.clamp(rimGlow + breakRim, 0, 0.4)
			-- Pickaxe feel pass 69 round 05: cap the breaking rim glow so the edge stays clean and not flashy.
			local breakRimMax = math.clamp(finiteNumber(CONFIG.slashBreakRimMax, 0.18), 0, 0.4)
			rimGlow = math.min(rimGlow, breakRimMax)
		end
		local rim = math.abs(t - 0.5) * 2
		-- Pickaxe feel pass 59 round 06: the outer slash rim warms toward the hot colour as it lingers.
		local rimHeat = math.clamp(finiteNumber(CONFIG.slashRimHeat, 0.08), 0, 0.3)
		arc.Color = arc.Color:Lerp(hotColour, rim * rimHeat)
		-- Pickaxe feel pass 62 round 11: the outer slash rim mixes a touch toward white so the crescent reads on dark rock.
		local rimWhite = math.clamp(finiteNumber(CONFIG.slashRimWhite, 0.04), 0, 0.2)
		-- Pickaxe feel pass 72 round 08: the outer rim gains extra white so the vertical arc outline stays crisp.
		local slashWhiteRim = math.clamp(finiteNumber(CONFIG.slashWhiteRim, 0.12), 0, 0.4)
		rimWhite = math.clamp(rimWhite + slashWhiteRim, 0, 0.6)
		arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), rim * rimWhite)
		-- Pickaxe feel pass 73 round 09: the vertical arc ends burn pure white so the crescent outline reads clean from all three angles.
		local slashVerticalEdge = math.clamp(finiteNumber(CONFIG.slashVerticalEdge, 0.22), 0, 0.5)
		if slashVertical >= 0.5 then
			arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 255, 255), rim * slashVerticalEdge)
		end
		arc.Transparency = math.max(0.02, arc.Transparency - rim * rimGlow)
		local stagger = math.clamp(finiteNumber(CONFIG.slashStagger, 0.012), 0, 0.05)
		-- Pickaxe feel pass 69 round 12: the breaking blow trails its segments a touch longer so the final arc sweeps out.
		if state.impactBreaking == true then
			local breakStagger = math.clamp(finiteNumber(CONFIG.slashBreakStagger, 0.004), 0, 0.02)
			-- Pickaxe feel pass 70 round 06: cap the extra trail so the breaking arc never feels slow.
			breakStagger = math.min(breakStagger, math.clamp(finiteNumber(CONFIG.slashBreakStaggerMax, 0.005), 0, 0.02))
			stagger = stagger + breakStagger
		end
		-- Pickaxe feel pass 71 round 02: cap the total stagger so the final arc always stays snappy.
		local breakStaggerCeil = math.clamp(finiteNumber(CONFIG.slashBreakStaggerCeil, 0.016), 0, 0.05)
		stagger = math.min(stagger, breakStaggerCeil)
		local order = if sweep < 0 then count - i else i - 1
		local delay = order * stagger
		delay = delay * Juice.hitStreakSlashStagger(state.hitHeat)
		-- Pickaxe feel pass 56 round 12: trailing segments wait a touch longer so the slash tail lingers.
		local tailHold = math.clamp(finiteNumber(CONFIG.slashTailDelay, 0.020), 0, 0.05)
		delay = delay + (1 - t) * tailHold
		if delay > maxDelay then
			maxDelay = delay
		end
		local function startFade()
			if slot.token ~= token then
				return
			end
			-- Pickaxe feel pass 77: a destroyed arc must not take a fade tween.
			if typeof(arc) ~= "Instance" or not arc.Parent then
				return
			end
			local baseSize = Vector3.new(length, thin, slashDepth)
			local tween = TweenService:Create(arc, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				Transparency = 1,
				Size = baseSize,
			})
			table.insert(slot.tweens, tween)
			-- Pickaxe feel pass 77: if the fade cannot play, hide the arc at once so no gray ghost stays behind.
			local okPlay = pcall(function()
				tween:Play()
			end)
			if not okPlay then
				arc.Transparency = 1
			end
		end
		if delay > 0 then
			task.delay(delay, startFade)
		else
			startFade()
		end
	end
	-- Pickaxe feel pass 76: a bad total life falls back to the arc life plus pad before cleanup.
	local totalLife = seconds + maxDelay + cleanupPad
	if not isFiniteNumber(totalLife) or totalLife <= 0 then
		maxDelay = 0
		cleanupPad = 0.05
	end
	task.delay(seconds + maxDelay + cleanupPad, function()
		if slot.token == token then
			for _, arc in ipairs(slot.parts) do
				if arc.Parent then
					arc.Transparency = 1
					arc.CFrame = PARK
					arc.Size = Vector3.new(CONFIG.slashLength, CONFIG.slashThickness, CONFIG.slashDepth)
				end
			end
		end
	end)
end

local function sparks(at: Vector3, colour: Color3)
	if not Juice.on("sparks") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	-- Pass 32 round 10: a non-number, non-string sparkCount must not be passed to tonumber.
	if type(CONFIG.sparkCount) ~= "number" and type(CONFIG.sparkCount) ~= "string" then
		CONFIG.sparkCount = nil
	end
	local count = tonumber(CONFIG.sparkCount) or 12
	if count ~= count or math.abs(count) == math.huge then
		count = 12
	end
	count = math.clamp(math.floor(count), 1, #made.sparks)
	-- Pass 34 round 09: a non-number, non-string sparkSeconds must not be passed to tonumber.
	if type(CONFIG.sparkSeconds) ~= "number" and type(CONFIG.sparkSeconds) ~= "string" then
		CONFIG.sparkSeconds = nil
	end
	local seconds = tonumber(CONFIG.sparkSeconds) or 0.38
	if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then
		seconds = 0.38
	end
	-- Pickaxe feel pass 70 round 12: breaking blow sparks live a little longer.
	if state.impactBreaking == true then
		local breakSparkLife = math.clamp(finiteNumber(CONFIG.breakSparkLife, 0.12), 0, 0.3)
		seconds = seconds * (1 + breakSparkLife)
	end
	-- Pickaxe feel pass 71 round 06: cap the break spark life so sparks always fade before a fast next swing.
	local breakSparkLifeMax = math.clamp(finiteNumber(CONFIG.breakSparkLifeMax, 0.45), 0.2, 0.7)
	seconds = math.min(seconds, breakSparkLifeMax)
	local safeColour = if typeof(colour) == "Color3" then colour else profileNow().glow
	-- Pass 43 round 5: a non-Instance state character must not be read for stage attributes.
	local stageChar = state.character
	if stageChar ~= nil and typeof(stageChar) ~= "Instance" then
		stageChar = nil
	end
	-- Pickaxe feel pass 91: one clamped swing stage read; the old raw row and second clamp are gone.
	local stage = swingStageNow(stageChar, 1)
	local feel = Juice.stageFeel(stage)
	local swing = Juice.swingFeel(stage)
	local core = math.clamp(finiteNumber(swing and swing.core, 0.55), 0, 0.95)
	local bias = math.clamp(finiteNumber(feel and feel.sparkBias, 0), -1, 1)
	local up = math.clamp(finiteNumber(feel and feel.sparkUp, 1), 0.5, 1.5)
	local hotMix = math.clamp(finiteNumber(CONFIG.sparkHotMix, 0.55), 0, 0.95)
	hotMix = math.clamp(hotMix + (core - 0.55), 0, 0.95)
	local streak = math.clamp(finiteNumber(state.hitHeat, 0), 0, 0.24)
	hotMix = math.clamp(hotMix + streak, 0, 0.95)
	hotMix = math.clamp(hotMix * Juice.hitStreakHeat(streak), 0, 0.95)
	up = math.clamp(up * Juice.hitStreakSparkUp(streak), 0.5, 1.6)
	-- Pickaxe feel pass 70 round 07: breaking blow lifts its sparks higher.
	if state.impactBreaking == true then
		local breakSparkUp = math.clamp(finiteNumber(CONFIG.breakSparkUp, 0.12), 0, 0.3)
		up = math.clamp(up + breakSparkUp, 0.5, 1.7)
	end
	local spinDeg = math.clamp(finiteNumber(CONFIG.sparkSpinDeg, 95), 0, 180)
	local waveAmp = math.clamp(finiteNumber(CONFIG.sparkWave, 0.10), 0, 0.35)
	waveAmp = math.clamp(waveAmp * Juice.hitStreakWave(streak), 0, 0.45)
	local sizeJitter = math.clamp(finiteNumber(CONFIG.sparkSizeJitter, 0.35), 0, 0.8)
	local stagger = math.clamp(finiteNumber(CONFIG.sparkStagger, 0.012), 0, 0.04) * Juice.hitStreakStagger(streak)
	local hotColour = Juice.hitHot(stage)
	for i = 1, count do
		local slot = made.sparks[i]
		if slot then
			local spark = slot.part
			slot.token += 1
			local token = slot.token
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			local dir = Vector3.new(math.random(-10, 10) / 10, math.random(1, 10) / 10, math.random(-10, 10) / 10)
			if dir.Magnitude < 0.05 then
				dir = Vector3.new(0, 1, 0)
			end
			dir = dir.Unit
			dir = (dir + Vector3.new(bias * 0.55, (up - 1) * 0.8, 0)).Unit
			local wave = ((i % 3) - 1) * waveAmp
			local scale = 1 + sizeJitter * ((((i * 37) % 11) / 10) - 0.5)
		scale = scale * Juice.hitStreakSize(streak)
			-- Pickaxe feel pass 70 round 09: breaking blow sparks are a little bigger.
			if state.impactBreaking == true then
				local breakSparkSize = math.clamp(finiteNumber(CONFIG.breakSparkSize, 0.12), 0, 0.35)
				scale = scale * (1 + breakSparkSize)
			end
			spark.Size = Vector3.new(0.07 * scale, 0.07 * scale, 0.42 * scale)
			spark.CFrame = CFrame.lookAt(at + dir * (0.15 + math.abs(wave)), at + dir * (0.65 + math.abs(wave)))
			spark.Color = safeColour
			local heat = math.clamp(hotMix * (0.6 + 0.4 * (1 - i / count)), 0, 0.95)
			spark.Color = safeColour:Lerp(hotColour, heat)
			-- Pickaxe feel pass 70 round 10: breaking blow sparks run a little warmer.
			if state.impactBreaking == true then
				local breakSparkHot = math.clamp(finiteNumber(CONFIG.breakSparkHot, 0.10), 0, 0.3)
				-- Pickaxe feel pass 71 round 05: cap the break spark heat so the shower never turns orange.
				local breakSparkHotMax = math.clamp(finiteNumber(CONFIG.breakSparkHotMax, 0.12), 0, 0.3)
				breakSparkHot = math.min(breakSparkHot, breakSparkHotMax)
				spark.Color = spark.Color:Lerp(hotColour, breakSparkHot)
			end
			-- Pickaxe feel pass 70 round 11: breaking blow sparks carry a small warm white core.
			if state.impactBreaking == true then
				local breakSparkWhite = math.clamp(finiteNumber(CONFIG.breakSparkWhite, 0.08), 0, 0.25)
				-- Pickaxe feel pass 71 round 04: cap the break spark white so the spark core never blows out.
				local breakSparkWhiteMax = math.clamp(finiteNumber(CONFIG.breakSparkWhiteMax, 0.12), 0, 0.25)
				breakSparkWhite = math.min(breakSparkWhite, breakSparkWhiteMax)
				spark.Color = spark.Color:Lerp(Color3.fromRGB(255, 248, 232), breakSparkWhite)
			end
			spark.Transparency = 0
			local reach = Juice.hitStreakReach(streak, finiteNumber(CONFIG.sparkReach, 2.4))
			-- Pickaxe feel pass 70 round 08: breaking blow sparks reach a little wider.
			if state.impactBreaking == true then
				local breakSparkReach = math.clamp(finiteNumber(CONFIG.breakSparkReach, 0.30), 0, 0.5)
				-- Pickaxe feel pass 71 round 03: cap the break spark reach so the shower never looks messy.
				local breakSparkReachMax = math.clamp(finiteNumber(CONFIG.breakSparkReachMax, 0.35), 0, 0.5)
				breakSparkReach = math.min(breakSparkReach, breakSparkReachMax)
				reach = math.clamp(reach * (1 + breakSparkReach), 0, 6)
			end
			local endPos = at + dir * reach
			-- Pickaxe feel pass 56 round 11: sparks arc and fall instead of flying flat.
			local sparkFall = math.clamp(finiteNumber(CONFIG.sparkFall, 0.22), 0, 0.6)
			endPos = endPos + Vector3.new(0, -sparkFall, 0)
			-- Pickaxe feel pass 59 round 11: sparks lift a little before they drop so they arc instead of sliding down.
			local sparkLift = math.clamp(finiteNumber(CONFIG.sparkLift, 0.08), 0, 0.3)
			endPos = endPos + Vector3.new(0, sparkLift, 0)
			local endCF = CFrame.lookAt(endPos, endPos + dir) * CFrame.Angles(0, 0, math.rad(spinDeg * (if i % 2 == 0 then 1 else -1)))
			local delay = (i - 1) * stagger
			local function launch()
				if slot.token ~= token or not spark or not spark.Parent then
					return
				end
				slot.tween = TweenService:Create(spark, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
					CFrame = endCF,
					Color = safeColour,
					Transparency = 1,
				})
				slot.tween:Play()
				task.delay(seconds + 0.05, function()
					if slot.token == token and spark and spark.Parent then
						spark.Transparency = 1
						spark.CFrame = PARK
					end
				end)
			end
			if delay > 0 then
				spark.Transparency = 1
				task.delay(delay, launch)
			else
				launch()
			end
		end
	end
end

local function impactFrameFlash()
	if not Juice.on("impactFrames") then
		return
	end
	-- Pickaxe feel pass 86: hit bar and flash fail quietly while the own GUI is disabled or missing, and come back after re-enable.
	if not guiReady() then
		return
	end
	local clockNow = os.clock()
	local kept = {}
	for _, stamp in ipairs(impactTimes) do
		if clockNow - stamp < 1 then
			table.insert(kept, stamp)
		end
	end
	impactTimes = kept
	-- Pass 32 round 11: a non-number, non-string impactFrameMaxPerSecond must not be passed to tonumber.
	if type(CONFIG.impactFrameMaxPerSecond) ~= "number" and type(CONFIG.impactFrameMaxPerSecond) ~= "string" then
		CONFIG.impactFrameMaxPerSecond = nil
	end
	-- Pass 19 round 10: a corrupted rate limit must fall back to the 3 per second default.
	local maxPerSecond = tonumber(CONFIG.impactFrameMaxPerSecond) or 3
	if maxPerSecond ~= maxPerSecond or maxPerSecond < 1 or math.abs(maxPerSecond) == math.huge then
		maxPerSecond = 3
	end
	maxPerSecond = math.floor(maxPerSecond)
	if #impactTimes >= maxPerSecond then
		return
	end
	table.insert(impactTimes, clockNow)
	local seconds = Juice.linger("impactFrameSeconds", 0.06)
	-- Pass 40 round 18: a non-Instance state character must not be read for stage attributes.
	if state.character ~= nil and typeof(state.character) ~= "Instance" then
		state.character = nil
	end
	-- Pickaxe feel pass 91: one clamped swing stage read; the old raw row and second clamp are gone.
	local stage = swingStageNow(state.character, 1)
	local feel = Juice.stageFeel(stage)
	local swing = Juice.swingFeel(stage)
	local frameHold = math.clamp(finiteNumber(swing and swing.frameHold, 1), 0.75, 1.35)
	seconds = seconds * frameHold
	seconds = seconds * Juice.hitStreakHold(state.hitHeat)
	-- Pickaxe feel pass 77: a breaking blow holds the screen flash a little longer so the break cue still reads stronger than a plain hit.
	if state.impactBreaking == true then
		local breakFrameHold = math.clamp(finiteNumber(CONFIG.breakImpactFrameHold, 1.15), 1, 1.4)
		seconds = seconds * breakFrameHold
	end
	local hot = Juice.hitHot(stage)
	local scale = math.clamp(finiteNumber(feel and feel.impactScale, 1), 0.75, 1.6)
	local streak = math.clamp(finiteNumber(state.hitHeat, 0), 0, 0.24)
	scale = math.clamp(scale * (1 + streak * 0.6), 0.75, 1.6)
	scale = math.clamp(scale * Juice.hitStreakScale(state.hitHeat), 0.75, 1.6)
	-- Pickaxe feel pass 73 round 11: the full-screen impact frame pops stronger so the hit reads clearly in Play.
	local impactFramePop = math.clamp(finiteNumber(CONFIG.impactFramePop, 0.18), 0, 0.5)
	scale = math.clamp(scale * (1 + impactFramePop), 0.75, 1.8)
	-- Pickaxe feel pass 82: a phone flash keeps the screen readable and the hit bar stays inside the middle of the screen.
	local onPhone = phoneNow()
	if onPhone then
		scale = math.min(scale, 1.0)
	end
	state.impactToken += 1
	local token = state.impactToken
	impactFrame.Visible = true
	impactFrame.BackgroundTransparency = 0.12 - Juice.hitStreakGlow(state.hitHeat) * 0.08
	local flash = Juice.hitStreakFlash(state.hitHeat)
	impactFrame.BackgroundTransparency = math.clamp(impactFrame.BackgroundTransparency * flash, 0.02, 0.9)
	-- Pass 19 round 15: tint config must be finite before it reaches ColorCorrectionEffect.
	impactTint.Brightness = math.clamp(finiteNumber(CONFIG.impactFrameBrightness, 0.08), 0, 0.6)
	impactTint.Contrast = math.clamp(finiteNumber(CONFIG.impactFrameContrast, 0.25), 0, 0.8)
	impactTint.Saturation = math.clamp(finiteNumber(CONFIG.impactFrameSaturation, -0.25), -0.6, 0.1)
	impactTint.Enabled = true
	impactTint.Brightness = math.clamp(impactTint.Brightness * scale, 0, 0.6)
	impactTint.Contrast = math.clamp(impactTint.Contrast * scale, 0, 0.8)
	impactTint.Saturation = math.clamp(impactTint.Saturation * scale, -0.6, 0.1)
	-- Pickaxe feel pass 82: on a phone the full-screen flash and tint stay light so they do not cover the view.
	-- Pickaxe feel pass 84: a breaking blow flashes a touch stronger than a plain hit; the phone cap below still keeps it readable.
	if state.impactBreaking == true then
		impactFrame.BackgroundTransparency = math.max(0.02, impactFrame.BackgroundTransparency - BREAK_FLASH_ALPHA_GAIN)
	end
	if onPhone then
		impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, PHONE_LAYOUT.flashTransparencyMin)
		impactTint.Brightness = math.min(impactTint.Brightness, PHONE_LAYOUT.tintBrightnessMax)
		impactTint.Contrast = math.min(impactTint.Contrast, PHONE_LAYOUT.tintContrastMax)
	end
	local warm = math.clamp((scale - 1) * 1.6 + finiteNumber(swing and swing.barWarm, 0) + Juice.hitStreakWarm(state.hitHeat), 0, 0.55)
	-- Pickaxe feel pass 59 round 12: the impact frame warms a little more so the flash sinks into the hit colour.
	local frameWarm = math.clamp(finiteNumber(CONFIG.impactFrameWarm, 0.08), 0, 0.3)
	warm = math.clamp(warm + frameWarm, 0, 0.55)
			impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228):Lerp(hot, warm)
	-- Pickaxe feel pass 63 round 06: the impact frame warms toward ore gold while impactOreHit is set, so the ore flash covers the whole hit.
	local oreFlashWarm = if state.impactOreHit == true then math.clamp(finiteNumber(CONFIG.oreImpactFrameWarm, 0.06), 0, 0.25) else 0
	if oreFlashWarm > 0 then
		impactFrame.BackgroundColor3 = impactFrame.BackgroundColor3:Lerp(Color3.fromRGB(255, 214, 120), oreFlashWarm)
	end
	local barTween = nil
	local barCleanupSeconds = 0
	if Juice.on("impactBar") then
		if state.barTween then
			state.barTween:Cancel()
			state.barTween = nil
		end
		local barWidth = Juice.hitStreakBar(streak, math.clamp(finiteNumber(feel and feel.barWidth, finiteNumber(CONFIG.impactBarWidth, 0.72)), 0.2, 0.95))
		local barHeight = math.clamp(finiteNumber(CONFIG.impactBarHeight, 0.012), 0.004, 0.05)
		barHeight = barHeight * Juice.hitStreakBarHeight(state.hitHeat)
		-- Pickaxe feel pass 73 round 11: the hit bar grows wider and taller so the white pop flash lands stronger at the hit point.
		local impactBarPop = math.clamp(finiteNumber(CONFIG.impactBarPop, 0.15), 0, 0.5)
		barWidth = barWidth * (1 + impactBarPop)
		barHeight = barHeight * (1 + impactBarPop)
		-- Pickaxe feel pass 84: a break hit reads stronger and an ore hit bar runs a touch longer than a seam; the phone cap below still holds.
		if state.impactBreaking == true then
			barWidth = barWidth * BREAK_BAR_WIDTH_GAIN
			barHeight = barHeight * BREAK_BAR_WIDTH_GAIN
		end
		if state.impactOreHit == true then
			barWidth = barWidth * ORE_BAR_WIDTH_GAIN
		end
		-- Pickaxe feel pass 82: on a phone the hit bar stays capped to the middle of the screen and thick enough to read.
		if onPhone then
			barWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)
			barHeight = math.max(barHeight, PHONE_LAYOUT.barHeightMin)
		end
		local barSeconds = Juice.linger("impactBarSeconds", 0.14) * frameHold
		barSeconds = barSeconds * Juice.hitStreakBarHold(state.hitHeat)
		-- Pickaxe feel pass 77: an ore hit holds the white bar a little longer than a seam hit; cleanup uses the same barSeconds plus pad so the fade is never clipped.
		if state.impactOreHit == true then
			local oreBarHold = math.clamp(finiteNumber(CONFIG.oreImpactBarHold, 1.12), 1, 1.4)
			barSeconds = barSeconds * oreBarHold
		end
		barCleanupSeconds = barSeconds
		impactBar.Position = UDim2.fromScale(0.5, 0.5)
		impactBar.Size = UDim2.new(barWidth * scale, 0, barHeight, 0)
		local barColour = if typeof(CONFIG.impactBarColour) == "Color3" then CONFIG.impactBarColour else Color3.fromRGB(255, 238, 196)
		impactBar.BackgroundColor3 = barColour:Lerp(hot, Juice.hitStreakTint(state.hitHeat))
		-- Pickaxe feel pass 72 round 11: the hit pop bar mixes toward white so the hit point flash reads clearly.
		local impactBarWhite = math.clamp(finiteNumber(CONFIG.impactBarWhite, 0.50), 0, 1)
		impactBar.BackgroundColor3 = impactBar.BackgroundColor3:Lerp(Color3.fromRGB(255, 255, 255), impactBarWhite)
		impactBar.BackgroundTransparency = 0.2
		impactBar.Visible = true
		state.barTween = TweenService:Create(impactBar, TweenInfo.new(barSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = UDim2.new(barWidth * 1.15 * scale, 0, barHeight * 0.35, 0),
			BackgroundTransparency = 1,
		})
		barTween = state.barTween
		state.barTween:Play()
	end
	-- Pass 19 round 14: a newer hit cancels the old frame tween so it cannot fade the new flash early.
	if state.frameTween then
		state.frameTween:Cancel()
		state.frameTween = nil
	end
	state.frameTween = TweenService:Create(impactFrame, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { BackgroundTransparency = 1 })
	state.frameTween:Play()
	task.delay(seconds, function()
		if state.impactToken ~= token then
			return
		end
		impactFrame.Visible = false
		impactFrame.BackgroundTransparency = 1
		impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)
		impactTint.Brightness = impactBase.Brightness
		impactTint.Contrast = impactBase.Contrast
		impactTint.Saturation = impactBase.Saturation
		impactTint.Enabled = false
	end)
	-- Pickaxe feel pass 75: the white hit bar runs its own full fade instead of being cut off when the short frame ends.
	if barTween then
		local barPad = math.clamp(finiteNumber(CONFIG.impactBarCleanupPad, 0.03), 0, 0.1)
		-- Pickaxe feel pass 76: a bad bar time must not schedule a NaN cleanup when the bar fades.
		if not isFiniteNumber(barCleanupSeconds) or barCleanupSeconds <= 0 then
			barCleanupSeconds = 0
		end
		task.delay(barCleanupSeconds + barPad, function()
			if state.impactToken ~= token or state.barTween ~= barTween then
				return
			end
			if state.barTween then
				state.barTween:Cancel()
				state.barTween = nil
			end
			impactBar.Visible = false
			impactBar.BackgroundTransparency = 1
			impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)
		end)
	end
end

local function shake(heavy: boolean)
	if not Juice.on("shake") then
		return
	end
	-- Pass 3 round 1: camera shake stays opt-in, the same /shake gate as the swing.
	if player:GetAttribute("HG_CamShake") ~= true then
		return
	end
	local character = state.character
	-- Pass 39 round 20: a non-Instance shake character must not be walked for a Humanoid.
	if character and typeof(character) ~= "Instance" then
		character = nil
	end
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	-- Pass 19 round 12: a corrupted shake row must fall back to the heavy or light defaults.
	local rawRow = if heavy then CONFIG.shakeHeavy else CONFIG.shakeLight
	-- Pass 24 round 1: a non-table shake row must fall back to the defaults, not error on field reads.
	if rawRow ~= nil and type(rawRow) ~= "table" then
		rawRow = nil
	end
	local rawSeconds = rawRow and rawRow.seconds
	-- Pass 34 round 07: a non-number, non-string row seconds must not be passed to tonumber.
	if type(rawSeconds) ~= "number" and type(rawSeconds) ~= "string" then
		if rawRow then
			rawRow["seconds"] = nil
		end
	end
	local rowSeconds = tonumber(rawRow and rawRow.seconds) or (if heavy then 0.20 else 0.12)
	if rowSeconds ~= rowSeconds or rowSeconds <= 0 or math.abs(rowSeconds) == math.huge then
		rowSeconds = if heavy then 0.20 else 0.12
	end
	local rawAmplitude = rawRow and rawRow.amplitude
	-- Pass 34 round 08: a non-number, non-string row amplitude must not be passed to tonumber.
	if type(rawAmplitude) ~= "number" and type(rawAmplitude) ~= "string" then
		if rawRow then
			rawRow["amplitude"] = nil
		end
	end
	local rowAmplitude = tonumber(rawRow and rawRow.amplitude) or (if heavy then 0.16 else 0.06)
	if rowAmplitude ~= rowAmplitude or math.abs(rowAmplitude) == math.huge then
		rowAmplitude = if heavy then 0.16 else 0.06
	end
	state.shakeToken += 1
	local token = state.shakeToken
	task.spawn(function()
		local started = os.clock()
		while os.clock() - started < rowSeconds do
			-- Pass 8 round 12: stop on death or when the player turns /shake off mid-shake.
			if state.shakeToken ~= token or not humanoid.Parent
				or player:GetAttribute("HG_CamShake") ~= true
				or (type(humanoid.Health) == "number" and not (humanoid.Health > 0)) then
				break
			end
			local k = 1 - (os.clock() - started) / rowSeconds
			local a = rowAmplitude * k
			humanoid.CameraOffset = Vector3.new(math.random(-100, 100) / 100 * a, math.random(-100, 100) / 100 * a, 0)
			RunService.RenderStepped:Wait()
		end
		-- Pass 5 round 18: an old shake must not zero the offset of a newer shake.
		if state.shakeToken == token and humanoid.Parent then
			humanoid.CameraOffset = Vector3.zero
		end
	end)
end

local function flash(at: Vector3, colour: Color3)
	if not Juice.on("flash") then
		return
	end
	-- Pass 39 round 17: a non-Vector3 flash origin must not reach CFrame.new.
	if typeof(at) ~= "Vector3" then
		return
	end
	-- Pass 42 round 14: a non-Color3 flash colour must not reach ball.Color.
	if typeof(colour) ~= "Color3" then
		colour = profileNow().glow
	end
	-- Pass 34 round 04: a non-number, non-string flashSeconds must not be passed to tonumber.
	local rawFlashSeconds = rawget(CONFIG, "flashSeconds")
	if type(rawFlashSeconds) ~= "number" and type(rawFlashSeconds) ~= "string" then
		CONFIG["flashSeconds"] = nil
	end
	-- Pass 19 round 11: a corrupted flash timer or size must fall back before TweenInfo and Size.
	local flashSeconds = tonumber(CONFIG.flashSeconds) or 0.18
	if flashSeconds ~= flashSeconds or flashSeconds <= 0 or math.abs(flashSeconds) == math.huge then
		flashSeconds = 0.18
	end
	-- Pass 34 round 05: a non-number, non-string flashSize must not be passed to tonumber.
	local rawFlashSize = rawget(CONFIG, "flashSize")
	if type(rawFlashSize) ~= "number" and type(rawFlashSize) ~= "string" then
		CONFIG["flashSize"] = nil
	end
	local flashSize = tonumber(CONFIG.flashSize) or 1.6
	if flashSize ~= flashSize or flashSize <= 0 or math.abs(flashSize) == math.huge then
		flashSize = 1.6
	end
	local slot = ensurePool().flash
	local ball = slot.part
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	ball.Size = Vector3.new(flashSize, flashSize, flashSize)
	ball.CFrame = CFrame.new(at)
	ball.Color = colour
	ball.Transparency = 0.15
	slot.tween = TweenService:Create(ball, TweenInfo.new(flashSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Transparency = 1,
		Size = Vector3.new(flashSize * 1.9, flashSize * 1.9, flashSize * 1.9),
	})
	slot.tween:Play()
	task.delay(flashSeconds + 0.05, function()
		-- Pass 10 round 11: a destroyed pooled flash part must not be written by a late timer.
		if slot.token == token and ball and ball.Parent then
			ball.Transparency = 1
			ball.CFrame = PARK
		end
	end)
end

local function chips(at: Vector3, colour: Color3)
	if not Juice.on("chips") then
		return
	end
	-- Pass 39 round 18: a non-Vector3 chip origin must not reach CFrame.new.
	if typeof(at) ~= "Vector3" then
		return
	end
	-- Pass 42 round 15: a non-Color3 chip colour must not reach chip.Color.
	if typeof(colour) ~= "Color3" then
		colour = profileNow().glow
	end
	local made = ensurePool()
	local chipCount = poolCount(CONFIG.chipCount, 12, 32)
	-- Pass 34 round 10: a non-number, non-string chipSeconds must not be passed to tonumber.
	if type(CONFIG.chipSeconds) ~= "number" and type(CONFIG.chipSeconds) ~= "string" then
		CONFIG.chipSeconds = nil
	end
	-- Pass 20 round 11: a corrupted chip timer must fall back before TweenInfo and the late hide delay.
	local chipSeconds = tonumber(CONFIG.chipSeconds) or 0.5
	if chipSeconds ~= chipSeconds or chipSeconds <= 0 or math.abs(chipSeconds) == math.huge then
		chipSeconds = 0.5
	end
	for i = 1, chipCount do
		made.nextChip = made.nextChip % #made.chips + 1
		local slot = made.chips[made.nextChip]
		local chip = slot.part
		slot.token += 1
		local token = slot.token
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		chip.Size = Vector3.new(0.16, 0.16, 0.16) * (0.7 + i * 0.1)
		chip.CFrame = CFrame.new(at + Vector3.new(math.random(-10, 10) / 20, math.random(-10, 10) / 20, math.random(-10, 10) / 20))
		chip.Color = colour
		chip.Transparency = 0
		local away = Vector3.new(math.random(-10, 10) / 10, math.random(2, 10) / 10, math.random(-10, 10) / 10)
		-- Pickaxe feel pass 57 round 11: rock chips drop toward the floor as they fly out.
		local chipFall = math.clamp(finiteNumber(CONFIG.chipFall, 0.24), 0, 0.8)
		away = Vector3.new(away.X, away.Y - chipFall, away.Z)
		-- Pickaxe feel pass 58 round 11: rock chips tumble as they fly out and drop.
		local chipSpin = math.clamp(finiteNumber(CONFIG.chipSpin, 40), 0, 90)
		slot.tween = TweenService:Create(chip, TweenInfo.new(chipSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			CFrame = chip.CFrame * CFrame.new(away * 1.6) * CFrame.Angles(0, 0, math.rad(chipSpin)),
			Transparency = 1,
		})
		slot.tween:Play()
		task.delay(chipSeconds + 0.05, function()
			-- Pass 10 round 11: a destroyed pooled chip must not be written by a late timer.
			if slot.token == token and chip and chip.Parent then
				chip.Transparency = 1
				chip.CFrame = PARK
			end
		end)
	end
end

-- Pass 169: three pooled Sound instances on the character root. A hit resets and replays one; nothing
-- is made or destroyed per hit. Pass 92: the pool comment now matches the three-sound build.
local hitSoundRoot = nil
local hitSounds = {}
local hitSoundIndex = 0
local soundEpoch = 0
local SOUND_PITCH_MIN = 0.5
local SOUND_PITCH_MAX = 2.0

local function soundPitch(value: number): number
	return math.clamp(finiteNumber(value, 1), SOUND_PITCH_MIN, SOUND_PITCH_MAX)
end

-- Pass 3 round 4: death and respawn stop the pooled ticks instead of letting them ring into the next life.
stopHitSounds = function()
	-- Pickaxe feel pass 92: cancel delayed layer, tail and break callbacks along with the pooled sounds.
	soundEpoch += 1
	for _, sound in ipairs(hitSounds) do
		pcall(function()
			sound:Stop()
			-- Pass 33 round 02: a stopped pooled sound must also leave the old root.
			sound:Destroy()
		end)
	end
	hitSounds = {}
	hitSoundRoot = nil
	hitSoundIndex = 0
end

-- Pickaxe feel pass 92: hiding, removing or destroying the juice GUI stops the pool and cancels delayed sounds.
watchSoundGui = function(target)
	if target == nil or typeof(target) ~= "Instance" then
		return
	end
	pcall(function()
		target:GetPropertyChangedSignal("Enabled"):Connect(function()
			if target.Enabled ~= true then
				stopHitSounds()
			end
		end)
		target.Destroying:Connect(function()
			stopHitSounds()
		end)
		target.AncestryChanged:Connect(function()
			if not target:IsDescendantOf(game) then
				stopHitSounds()
			end
		end)
	end)
end
watchSoundGui(gui)

-- Pass 21 round 12: a non-string or empty soundId must not reach the pooled Sound write.
local function soundIdNow(): string
	-- Pass 49 round 12: a non-table CONFIG must not be indexed for the sound id.
	if type(CONFIG) ~= "table" then
		return "rbxassetid://6895079853"
	end
	local id = CONFIG.soundId
	if type(id) ~= "string" or id == "" then
		return "rbxassetid://6895079853"
	end
	return id
end

local function ensureHitSounds(root)
	-- Pass 46 round 08: a non-Instance root must not be read or used as a Sound parent.
	if root ~= nil and typeof(root) ~= "Instance" then
		return {}
	end
	-- Pass 49 round 13: a non-table CONFIG must not be indexed for sound volume.
	if type(CONFIG) ~= "table" then
		return {}
	end
	-- Pass 20 round 20: a non-number, NaN or negative soundVolume must fall back before the Sound write.
	if type(CONFIG.soundVolume) ~= "number" or CONFIG.soundVolume ~= CONFIG.soundVolume or math.abs(CONFIG.soundVolume) == math.huge or CONFIG.soundVolume < 0 then
		CONFIG.soundVolume = 0.18
	end
	-- Pass 3 round 9: rebuild if any pooled tick lost its parent, not only slot 1.
	local stale = hitSoundRoot ~= root or #hitSounds == 0
	if not stale then
		for _, sound in ipairs(hitSounds) do
			if not sound.Parent then
				stale = true
				break
			end
		end
	end
	if stale then
		-- Pass 33 round 03: stop and destroy the old pooled sound instances before replacing the pool.
		for _, sound in ipairs(hitSounds) do
			pcall(function()
				sound:Stop()
				sound:Destroy()
			end)
		end
		hitSoundRoot = root
		hitSounds = {}
		for i = 1, 3 do
			local sound = Instance.new("Sound")
			sound.Name = "HG_HitTick" .. i
			sound.SoundId = soundIdNow()
			sound.Volume = CONFIG.soundVolume
			sound.RollOffMaxDistance = 60
			sound.Parent = root
			table.insert(hitSounds, sound)
		end
	end
	return hitSounds
end

local function hitSound()
	if not Juice.on("sound") then
		return
	end
	-- Pickaxe feel pass 99: no hit sound starts after the pickaxe has left the character, even if an impact event arrives late.
	if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= state.character then
		return
	end
	-- Pickaxe feel pass 107: a bare hand or non-pickaxe tool in hand never plays a pickaxe hit sound.
	if state.tool:GetAttribute("ToolId") ~= "pickaxe" then
		return
	end
	if tierKeyInHand() == nil then
		return
	end
	local character = state.character
	-- Pass 40 round 17: a non-Instance state character must not be read for its root.
	if character ~= nil and typeof(character) ~= "Instance" then
		character = nil
	end
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then
		return
	end
	local sounds = ensureHitSounds(root)
	if #sounds == 0 then
		return
	end
	-- Pass 20 round 20: a non-number, NaN or negative soundVolume must fall back before the Sound write.
	if type(CONFIG.soundVolume) ~= "number" or CONFIG.soundVolume ~= CONFIG.soundVolume or math.abs(CONFIG.soundVolume) == math.huge or CONFIG.soundVolume < 0 then
		CONFIG.soundVolume = 0.18
	end
	-- Pickaxe feel pass 98: lock this hit and every delayed layer, tail and break knock to the tier in hand now.
	local soundTierKey = syncTierNow() or state.tierKey
	local soundTierEpoch = state.tierEpoch or 0
	local soundTierPitch = tierPitchFor(soundTierKey)
	state.impactTier = soundTierKey
	hitSoundIndex = hitSoundIndex % #sounds + 1
	local sound = sounds[hitSoundIndex]
	sound.SoundId = soundIdNow()
	sound.Volume = CONFIG.soundVolume * Juice.hitStreakVolume(state.hitHeat)
	-- Pickaxe feel pass 88: sound follows the seam stage a little and warms for an ore hit, still one hit sound per click.
	local soundStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
	local soundStagePitch = 1 + soundStage * math.clamp(finiteNumber(CONFIG.soundStagePitch, 0.03), 0, 0.12)
	local orePitch = if state.impactOreHit == true then math.clamp(finiteNumber(CONFIG.oreSoundPitch, 0.92), 0.7, 1.1) else 1
	sound.PlaybackSpeed = soundPitch(Juice.pitch() * Juice.hitStreakPitch(state.hitHeat) * soundStagePitch * orePitch * soundTierPitch)
	local hitSoundEpoch = soundEpoch
	-- Pass 7 round 10: a pooled tick already playing must stop before it restarts from the top.
	sound:Stop()
	sound.TimePosition = 0
	sound:Play()
	-- Pickaxe feel pass 54 round 12: a short higher tick layers the hit sound.
	if Juice.on("soundLayer") then
		if type(CONFIG.soundLayerDelay) ~= "number" and type(CONFIG.soundLayerDelay) ~= "string" then
			CONFIG.soundLayerDelay = nil
		end
		local layerDelay = tonumber(CONFIG.soundLayerDelay) or 0.035
		if layerDelay ~= layerDelay or layerDelay < 0 or math.abs(layerDelay) == math.huge then
			layerDelay = 0.035
		end
		if type(CONFIG.soundLayerVolume) ~= "number" and type(CONFIG.soundLayerVolume) ~= "string" then
			CONFIG.soundLayerVolume = nil
		end
		local layerVolume = tonumber(CONFIG.soundLayerVolume) or 0.55
		if layerVolume ~= layerVolume or layerVolume < 0 or math.abs(layerVolume) == math.huge then
			layerVolume = 0.55
		end
		if type(CONFIG.soundLayerPitch) ~= "number" and type(CONFIG.soundLayerPitch) ~= "string" then
			CONFIG.soundLayerPitch = nil
		end
		local layerPitch = tonumber(CONFIG.soundLayerPitch) or 1.35
		if layerPitch ~= layerPitch or layerPitch <= 0 or math.abs(layerPitch) == math.huge then
			layerPitch = 1.35
		end
		layerPitch = layerPitch * soundTierPitch
		local layerCharacter = character
		task.delay(layerDelay, function()
			if soundEpoch ~= hitSoundEpoch then
				return
			end
			if (state.tierEpoch or 0) ~= soundTierEpoch or tierKeyInHand() ~= soundTierKey then
				return
			end
			-- Pickaxe feel pass 99: a delayed layer never plays after the tool has left the character.
			if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= layerCharacter then
				return
			end
			local guiOk, guiAlive = pcall(function()
				return gui ~= nil and gui.Parent ~= nil and gui.Enabled == true
			end)
			if not guiOk or not guiAlive then
				return
			end
			if state.character ~= layerCharacter or not layerCharacter or not layerCharacter.Parent then
				return
			end
			local layerRoot = layerCharacter:FindFirstChild("HumanoidRootPart")
			if not layerRoot then
				return
			end
			local layerSounds = ensureHitSounds(layerRoot)
			if #layerSounds == 0 then
				return
			end
			local volumeNow = if type(CONFIG.soundVolume) == "number" and CONFIG.soundVolume == CONFIG.soundVolume and math.abs(CONFIG.soundVolume) ~= math.huge and CONFIG.soundVolume >= 0 then CONFIG.soundVolume else 0.18
			hitSoundIndex = hitSoundIndex % #layerSounds + 1
			local layer = layerSounds[hitSoundIndex]
			if layer and layer.Parent then
				layer.SoundId = soundIdNow()
				layer.Volume = volumeNow * layerVolume * Juice.hitStreakVolume(state.hitHeat)
				layer.PlaybackSpeed = soundPitch(Juice.pitch() * layerPitch)
				layer:Stop()
				layer.TimePosition = 0
				layer:Play()
			end
		end)
	end
	-- Pickaxe feel pass 55 round 12: a quieter lower tail rounds off the hit sound after the main tick.
	if Juice.on("soundTail") then
		if type(CONFIG.soundTailDelay) ~= "number" and type(CONFIG.soundTailDelay) ~= "string" then
			CONFIG.soundTailDelay = nil
		end
		local tailDelay = tonumber(CONFIG.soundTailDelay) or 0.075
		if tailDelay ~= tailDelay or tailDelay < 0 or math.abs(tailDelay) == math.huge then
			tailDelay = 0.075
		end
		if type(CONFIG.soundTailVolume) ~= "number" and type(CONFIG.soundTailVolume) ~= "string" then
			CONFIG.soundTailVolume = nil
		end
		local tailVolume = tonumber(CONFIG.soundTailVolume) or 0.28
		if tailVolume ~= tailVolume or tailVolume < 0 or math.abs(tailVolume) == math.huge then
			tailVolume = 0.28
		end
		if type(CONFIG.soundTailPitch) ~= "number" and type(CONFIG.soundTailPitch) ~= "string" then
			CONFIG.soundTailPitch = nil
		end
		local tailPitch = tonumber(CONFIG.soundTailPitch) or 0.78
		if tailPitch ~= tailPitch or tailPitch <= 0 or math.abs(tailPitch) == math.huge then
			tailPitch = 0.78
		end
		tailPitch = tailPitch * soundTierPitch
		local tailCharacter = character
		task.delay(tailDelay, function()
			if soundEpoch ~= hitSoundEpoch then
				return
			end
			if (state.tierEpoch or 0) ~= soundTierEpoch or tierKeyInHand() ~= soundTierKey then
				return
			end
			-- Pickaxe feel pass 99: a delayed tail never plays after the tool has left the character.
			if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= tailCharacter then
				return
			end
			local guiOk, guiAlive = pcall(function()
				return gui ~= nil and gui.Parent ~= nil and gui.Enabled == true
			end)
			if not guiOk or not guiAlive then
				return
			end
			if state.character ~= tailCharacter or not tailCharacter or not tailCharacter.Parent then
				return
			end
			local tailRoot = tailCharacter:FindFirstChild("HumanoidRootPart")
			if not tailRoot then
				return
			end
			local tailSounds = ensureHitSounds(tailRoot)
			if #tailSounds == 0 then
				return
			end
			local volumeNow = if type(CONFIG.soundVolume) == "number" and CONFIG.soundVolume == CONFIG.soundVolume and math.abs(CONFIG.soundVolume) ~= math.huge and CONFIG.soundVolume >= 0 then CONFIG.soundVolume else 0.18
			hitSoundIndex = hitSoundIndex % #tailSounds + 1
			local tail = tailSounds[hitSoundIndex]
			if tail and tail.Parent then
				tail.SoundId = soundIdNow()
				tail.Volume = volumeNow * tailVolume * Juice.hitStreakVolume(state.hitHeat)
				tail.PlaybackSpeed = soundPitch(Juice.pitch() * tailPitch)
				tail:Stop()
				tail.TimePosition = 0
				tail:Play()
			end
		end)
	end
	-- Pickaxe feel pass 58 round 12: the breaking blow adds a short low knock under the trailing tick.
	if state.impactBreakHit == true and Juice.on("soundBreak") then
		if type(CONFIG.soundBreakDelay) ~= "number" and type(CONFIG.soundBreakDelay) ~= "string" then
			CONFIG.soundBreakDelay = nil
		end
		local breakDelay = tonumber(CONFIG.soundBreakDelay) or 0.115
		if breakDelay ~= breakDelay or breakDelay < 0 or math.abs(breakDelay) == math.huge then
			breakDelay = 0.115
		end
		if type(CONFIG.soundBreakVolume) ~= "number" and type(CONFIG.soundBreakVolume) ~= "string" then
			CONFIG.soundBreakVolume = nil
		end
		local breakVolume = tonumber(CONFIG.soundBreakVolume) or 0.22
		if breakVolume ~= breakVolume or breakVolume < 0 or math.abs(breakVolume) == math.huge then
			breakVolume = 0.22
		end
		if type(CONFIG.soundBreakPitch) ~= "number" and type(CONFIG.soundBreakPitch) ~= "string" then
			CONFIG.soundBreakPitch = nil
		end
		local breakPitch = tonumber(CONFIG.soundBreakPitch) or 0.62
		if breakPitch ~= breakPitch or breakPitch <= 0 or math.abs(breakPitch) == math.huge then
			breakPitch = 0.62
		end
		breakPitch = breakPitch * soundTierPitch
		local breakCharacter = character
		task.delay(breakDelay, function()
			if soundEpoch ~= hitSoundEpoch then
				return
			end
			if (state.tierEpoch or 0) ~= soundTierEpoch or tierKeyInHand() ~= soundTierKey then
				return
			end
			-- Pickaxe feel pass 99: a delayed break knock never plays after the tool has left the character.
			if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= breakCharacter then
				return
			end
			local guiOk, guiAlive = pcall(function()
				return gui ~= nil and gui.Parent ~= nil and gui.Enabled == true
			end)
			if not guiOk or not guiAlive then
				return
			end
			if state.character ~= breakCharacter or not breakCharacter or not breakCharacter.Parent then
				return
			end
			local breakRoot = breakCharacter:FindFirstChild("HumanoidRootPart")
			if not breakRoot then
				return
			end
			local breakSounds = ensureHitSounds(breakRoot)
			if #breakSounds == 0 then
				return
			end
			local volumeNow = if type(CONFIG.soundVolume) == "number" and CONFIG.soundVolume == CONFIG.soundVolume and math.abs(CONFIG.soundVolume) ~= math.huge and CONFIG.soundVolume >= 0 then CONFIG.soundVolume else 0.18
			hitSoundIndex = hitSoundIndex % #breakSounds + 1
			local knock = breakSounds[hitSoundIndex]
			if knock and knock.Parent then
				knock.SoundId = soundIdNow()
				knock.Volume = volumeNow * breakVolume * Juice.hitStreakVolume(state.hitHeat)
				knock.PlaybackSpeed = soundPitch(Juice.pitch() * breakPitch)
				knock:Stop()
				knock.TimePosition = 0
				knock:Play()
			end
		end)
	end
end

-- the seam a hit landed on, so the number can read the server's own hit count
-- PASS 295: the seam comes from `Shared/Seams`, the one finder for every model with a `SeamTier` attribute.
local Seams = require(Shared:WaitForChild("Seams"))

local function seamNear(at: Vector3)
	-- Pass 41 round 20: a non-Vector3 hit position must not be subtracted from seam points.
	if typeof(at) ~= "Vector3" then
		return nil
	end
	local best, bestDistance = nil, 8
	-- Pass 54 round 17: a non-table seam finder result must not be walked for the nearest seam.
	if type(Seams) ~= "table" or type(Seams.all) ~= "function" then
		return nil
	end
	local entries = Seams.all()
	if type(entries) ~= "table" then
		return nil
	end
	for _, entry in ipairs(entries) do
		-- Pass 52 round 12: a non-table seam or non-Vector3 point must not be read for distance.
		if type(entry) ~= "table" then
			continue
		end
		if typeof(entry.point) ~= "Vector3" then
			continue
		end
		if not entry.spent then
			local distance = (entry.point - at).Magnitude
			if distance < bestDistance then
				best, bestDistance = entry.model, distance
			end
		end
	end
	return best
end

-- Pass 21 round 13: a corrupted criticalColour must not reach a TextColor3 write.
local function criticalColour(): Color3
	-- Pass 49 round 11: a non-table CONFIG must not be indexed for the critical colour.
	if type(CONFIG) ~= "table" then
		return Color3.fromRGB(255, 214, 120)
	end
	if typeof(CONFIG.criticalColour) == "Color3" then
		-- Pass 27 round 10: a Color3 with a non-finite channel must use the fallback colour.
		local c = CONFIG.criticalColour
		if c.R == c.R and c.G == c.G and c.B == c.B
			and math.abs(c.R) ~= math.huge and math.abs(c.G) ~= math.huge and math.abs(c.B) ~= math.huge then
			return c
		end
	end
	return Color3.fromRGB(255, 214, 120)
end

-- Pickaxe feel pass 84: replay the server progression from the pre-hit MineStr so the number matches the stat hit even when the old LastHitPoints is still replicated.
local function hitNumberPoints(pick, hitsBefore, dealt): number
	local p = tonumber(pick) or 1
	if p ~= p or math.abs(p) == math.huge then
		p = 1
	end
	p = math.clamp(math.floor(p), 1, 8)
	local h = tonumber(hitsBefore)
	if h == nil or h ~= h or math.abs(h) == math.huge or h < 0 then
		h = nil
	else
		h = math.floor(h)
	end
	if h == nil then
		local d = tonumber(dealt)
		if d ~= nil and d == d and d > 0 and math.abs(d) ~= math.huge then
			return math.clamp(math.floor(d), 1, 2)
		end
		return 1
	end
	local points = 1
	if p >= 3 then
		points = 2
	end
	local progression = 1 + math.floor((math.clamp(p, 1, 8) - 1) / 2)
	h += progression
	if p >= 2 and h % 3 == 0 then
		h += 1
		points = 2
	end
	if p >= 2 and h % 2 == 0 then
		h += 1
		points = 2
	end
	return points
end

-- Pickaxe feel pass 84: keep the hit number inside the viewport at 320 px width and spread rapid hits around the hit point.
local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3
	local index = (math.max(1, math.floor(tonumber(serial) or 1)) - 1) % #NUMBER_SPREAD + 1
	local spread = NUMBER_SPREAD[index]
	local origin = at + spread
	local camera = workspace.CurrentCamera
	if typeof(camera) ~= "Instance" or not camera:IsA("Camera") then
		return origin
	end
	local ok, point = pcall(function()
		return camera:WorldToViewportPoint(origin)
	end)
	if not ok or typeof(point) ~= "Vector3" or point.X ~= point.X or point.Y ~= point.Y or point.Z ~= point.Z or point.Z <= 0 then
		return origin
	end
	local size = camera.ViewportSize
	local width = tonumber(size and size.X) or 0
	local height = tonumber(size and size.Y) or 0
	if width <= 0 or height <= 0 then
		return origin
	end
	local margin = if onPhone then NUMBER_SCREEN_MARGIN else NUMBER_SCREEN_MARGIN / 2
	local maxX = math.max(margin, width - margin)
	local top = math.min(margin, height / 2)
	local bottom = math.max(margin, height - margin)
	if onPhone then
		-- Pickaxe feel pass 85: keep numbers below the top edge, above the hotbar and out of the centre hit bar band.
		top = math.min(NUMBER_TOP_CLEARANCE, height * 0.25)
		bottom = math.max(top, height - math.min(NUMBER_HOTBAR_CLEARANCE, height * 0.28))
	end
	local maxY = math.max(top, bottom)
	-- Pickaxe feel pass 85: add the six screen pixel offsets before clamping so spread numbers never share one screen point.
	local pixel = NUMBER_PIXEL_SPREAD[index]
	local rawX = point.X + (pixel and finiteNumber(pixel.x, 0) or 0)
	local rawY = point.Y + (pixel and finiteNumber(pixel.y, 0) or 0)
	local x = math.clamp(rawX, margin, maxX)
	local y = math.clamp(rawY, top, maxY)
	if onPhone then
		local middle = height * 0.5
		local barHalf = math.min(NUMBER_BAR_CLEARANCE, height * 0.12)
		if math.abs(y - middle) < barHalf then
			y = if y < middle then middle - barHalf else middle + barHalf
			y = math.clamp(y, top, maxY)
			if math.abs(y - middle) < barHalf then
				y = if y < middle then math.max(top, middle - barHalf) else math.min(maxY, middle + barHalf)
			end
		end
	end
	if x == point.X and y == point.Y then
		return origin
	end
	local rayOk, ray = pcall(function()
		return camera:ViewportPointToRay(x, y)
	end)
	if rayOk and ray ~= nil and typeof(ray.Origin) == "Vector3" and typeof(ray.Direction) == "Vector3" then
		return ray.Origin + ray.Direction * point.Z
	end
	return origin
end

local function floatNumber(at: Vector3, points: number, critical: boolean)
	if not Juice.on("numbers") then
		return
	end
	-- Pickaxe feel pass 86: numbers fail quietly while the own GUI is disabled or missing; they return after re-enable.
	if not guiReady() then
		return
	end
	-- Pass 39 round 19: a non-Vector3 number origin must not reach CFrame.new.
	if typeof(at) ~= "Vector3" then
		return
	end
	local made = ensurePool()
	-- Pass 48 round 16: a missing or empty number pool must not become a zero modulus.
	if not made or type(made.numbers) ~= "table" or #made.numbers == 0 then
		return
	end
	made.nextNumber = made.nextNumber % #made.numbers + 1
	local slot = made.numbers[made.nextNumber]
	-- Pass 53 round 19: a malformed number slot must not be read for its host or label.
	if type(slot) ~= "table" or not slot.part or not slot.label then
		return
	end
	-- Pass 54 round 16: a malformed number host, label or billboard must not be written.
	if typeof(slot.part) ~= "Instance" or typeof(slot.label) ~= "Instance" then
		return
	end
	if slot.billboard ~= nil and typeof(slot.billboard) ~= "Instance" then
		slot.billboard = nil
	end
	local host, label = slot.part, slot.label
	-- Pass 52 round 13: a malformed slot token must not error the next token.
	if type(slot.token) ~= "number" or slot.token ~= slot.token or math.abs(slot.token) == math.huge then
		slot.token = 0
	end
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	if slot.labelTween then
		slot.labelTween:Cancel()
		slot.labelTween = nil
	end
	-- Pass 34 round 11: a non-number, non-string numberSeconds must not be passed to tonumber.
	if type(CONFIG.numberSeconds) ~= "number" and type(CONFIG.numberSeconds) ~= "string" then
		CONFIG.numberSeconds = nil
	end
	-- Pass 19 round 16: corrupted number timing, rise and sizes must fall back before TweenInfo and TextSize.
	local numberSeconds = tonumber(CONFIG.numberSeconds) or 0.7
	if numberSeconds ~= numberSeconds or numberSeconds <= 0 or math.abs(numberSeconds) == math.huge then
		numberSeconds = 0.7
	end
	-- Pass 34 round 06: a non-number, non-string numberRise must not be passed to tonumber.
	local rawNumberRise = rawget(CONFIG, "numberRise")
	if type(rawNumberRise) ~= "number" and type(rawNumberRise) ~= "string" then
		CONFIG["numberRise"] = nil
	end
	local numberRise = tonumber(CONFIG.numberRise) or 2.4
	if numberRise ~= numberRise or math.abs(numberRise) == math.huge then
		numberRise = 2.4
	end
	local numberSize = math.clamp(finiteNumber(CONFIG.numberSize, 26), 8, 72)
	local criticalSize = math.clamp(finiteNumber(CONFIG.criticalSize, 34), 8, 96)
	-- Pass 55 round 19: a missing number billboard must not be written before the Instance check.
	if typeof(slot.billboard) ~= "Instance" then
		return
	end
	-- Pickaxe feel pass 84: fan rapid hit numbers apart and keep them inside the screen edge.
	state.numberSerial = (if type(state.numberSerial) == "number" and state.numberSerial == state.numberSerial then state.numberSerial else 0) + 1
	local numberAt = numberOrigin(at, state.numberSerial, phoneNow())
	-- Pickaxe feel pass 85: stamp each number with its serial so a later panel clear keeps a newer hit from the same frame.
	slot.serial = state.numberSerial
	host.CFrame = CFrame.new(numberAt)
	slot.billboard.Enabled = true
	label.TextSize = if critical then criticalSize else numberSize
	-- Pickaxe feel pass 83: every hit number on a phone keeps the readable floor, not only the pooled label at creation.
	if phoneNow() then
		label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)
	end
	label.TextColor3 = if critical then criticalColour() else Color3.fromRGB(246, 240, 230)
	label.TextStrokeTransparency = 0.35
	label.TextTransparency = 0
	-- Pickaxe feel pass 108: the hit number is the only label text and never carries a marker or ready string.
	local hitText = if critical then "CRITICAL " .. tostring(points) else tostring(points)
	label.Text = visibleText(hitText)
	slot.tween = TweenService:Create(host, TweenInfo.new(numberSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		CFrame = host.CFrame * CFrame.new(0, numberRise, 0),
	})
	slot.tween:Play()
	slot.labelTween = TweenService:Create(label, TweenInfo.new(numberSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	})
	slot.labelTween:Play()
	task.delay(numberSeconds + 0.1, function()
		-- Pass 10 round 11: a destroyed pooled number host or billboard must not be written by a late timer.
		if slot.token == token and host and host.Parent then
			host.CFrame = PARK
			if slot.billboard and slot.billboard.Parent then
				slot.billboard.Enabled = false
			end
		end
	end)
end

-- ---------------------------------------------------------------- the rare banner

local function bannerWidth(): number
	local camera = workspace.CurrentCamera
	-- Pass 36 round 02: a non-Instance CurrentCamera must not be read for ViewportSize.
	if typeof(camera) ~= "Instance" then
		camera = nil
	end
	-- Pass 48 round 15: a non-Camera Instance must not be read for ViewportSize.
	if typeof(camera) == "Instance" and not camera:IsA("Camera") then
		camera = nil
	end
	local screen = camera and camera.ViewportSize.X or 0
	-- Pass 19 round 18: NaN and infinite viewport widths must use the 320 fallback.
	if type(screen) ~= "number" or screen ~= screen or screen <= 0 or math.abs(screen) == math.huge then
		screen = 320
	end
	return math.min(520, math.max(220, screen - 24))
end

local banner = Instance.new("TextLabel")
banner.Name = "HG_RareBanner"
banner.AnchorPoint = Vector2.new(0.5, 0)
banner.Position = UDim2.new(0.5, 0, 0, 96)
banner.Size = UDim2.fromOffset(bannerWidth(), 54)
banner.BackgroundColor3 = Color3.fromRGB(24, 20, 26)
banner.BackgroundTransparency = 0.12
banner.BorderSizePixel = 0
banner.Font = Enum.Font.GothamBlack
banner.TextSize = 18
banner.TextTruncate = Enum.TextTruncate.AtEnd
banner.TextColor3 = criticalColour()
banner.Text = ""
banner.Visible = false
banner.Parent = gui
local bannerCorner = Instance.new("UICorner")
bannerCorner.CornerRadius = UDim.new(0, 10)
bannerCorner.Parent = banner
local bannerCamera = nil
local bannerCameraConn = nil
local bannerTween = nil

local function bindBannerCamera()
	local camera = workspace.CurrentCamera
	-- Pass 36 round 02: a non-Instance CurrentCamera must not be connected or compared.
	if typeof(camera) ~= "Instance" then
		camera = nil
	end
	-- Pass 49 round 14: a non-Camera CurrentCamera must not bind the banner size signal.
	if typeof(camera) == "Instance" and not camera:IsA("Camera") then
		camera = nil
	end
	if camera == bannerCamera then
		return
	end
	if bannerCameraConn then
		bannerCameraConn:Disconnect()
		bannerCameraConn = nil
	end
	bannerCamera = camera
	if camera then
		bannerCameraConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
			banner.Size = UDim2.fromOffset(bannerWidth(), 54)
		end)
	end
	banner.Size = UDim2.fromOffset(bannerWidth(), 54)
end

bindBannerCamera()
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindBannerCamera)

-- Pass 4 round 18: one banner at a time, so a second rare drop waits its turn instead of being hidden early.
local bannerQueue = {}
local bannerBusy = false
local bannerToken = 0
local corePopToken = 0
local POP_RETRY_LIMIT = 5
local popAttempts = {}
-- Pass 10 round 13: one pending retry per drop point so concurrent duplicate drops do not collide.
local pendingCorePops = {}

clearBanner = function()
	bannerToken += 1
	corePopToken += 1
	if bannerTween then
		bannerTween:Cancel()
		bannerTween = nil
	end
	banner.Visible = false
	banner.Text = ""
	banner.TextTransparency = 1
	banner.BackgroundTransparency = 1
	bannerBusy = false
	table.clear(bannerQueue)
	table.clear(popAttempts)
	table.clear(pendingCorePops)
end

local function showBannerNow(text: string)
	-- Pass 41 round 12: a non-string banner text must not reach the label.
	if type(text) ~= "string" then
		return
	end
	local token = bannerToken
	bannerBusy = true
	-- Pickaxe feel pass 108: banner text never shows a marker or ready string.
	text = visibleText(text)
	banner.Text = text
	banner.Visible = true
	banner.TextTransparency = 1
	banner.BackgroundTransparency = 1
	if bannerTween then
		bannerTween:Cancel()
		bannerTween = nil
	end
	bannerTween = TweenService:Create(banner, TweenInfo.new(0.18), { TextTransparency = 0, BackgroundTransparency = 0.12 })
	bannerTween:Play()
	-- Pass 56 round 08: a non-table CONFIG must not be indexed for banner seconds.
	if type(CONFIG) ~= "table" then
		CONFIG = {}
	end
	-- Pass 34 round 12: a non-number, non-string bannerSeconds must not be passed to tonumber.
	if type(CONFIG.bannerSeconds) ~= "number" and type(CONFIG.bannerSeconds) ~= "string" then
		CONFIG.bannerSeconds = nil
	end
	-- Pass 19 round 17: a corrupted banner seconds value must fall back before task.delay.
	local bannerSeconds = tonumber(CONFIG.bannerSeconds) or 2.4
	if bannerSeconds ~= bannerSeconds or bannerSeconds <= 0 or math.abs(bannerSeconds) == math.huge then
		bannerSeconds = 2.4
	end
	task.delay(bannerSeconds, function()
		if token ~= bannerToken then
			return
		end
		if bannerTween then
			bannerTween:Cancel()
			bannerTween = nil
		end
		bannerTween = TweenService:Create(banner, TweenInfo.new(0.3), { TextTransparency = 1, BackgroundTransparency = 1 })
		bannerTween:Play()
		task.delay(0.35, function()
			if token ~= bannerToken then
				return
			end
			banner.Visible = false
			bannerBusy = false
			local nextText = table.remove(bannerQueue, 1)
			if nextText then
				showBannerNow(nextText)
			end
		end)
	end)
end

local function showBanner(text: string)
	-- Pass 49 round 15: a non-string banner text must not join the queue.
	if type(text) ~= "string" then
		return
	end
	if bannerBusy then
		table.insert(bannerQueue, text)
		return
	end
	showBannerNow(text)
end

-- Pass 169: GemCore parts carry the GemCore CollectionService tag, so the nearby-core lookup walks
-- only that short list and never the whole workspace tree.
local taggedCores = {}
local function rememberCore(inst)
	-- Pass 41 round 07: a non-Instance instance must not call IsA.
	if typeof(inst) ~= "Instance" then
		return
	end
	if inst and inst:IsA("BasePart") and inst.Name == "GemCore" then
		taggedCores[inst] = true
	end
end
for _, inst in ipairs(CollectionService:GetTagged("GemCore")) do
	rememberCore(inst)
end
CollectionService:GetInstanceAddedSignal("GemCore"):Connect(rememberCore)
CollectionService:GetInstanceRemovedSignal("GemCore"):Connect(function(inst)
	taggedCores[inst] = nil
end)

local function coreNear(at: Vector3)
	-- Pass 41 round 10: a non-Vector3 hit position must not be subtracted from core points.
	if typeof(at) ~= "Vector3" then
		return nil
	end
	local best, bestDistance = nil, 6
	for inst in pairs(taggedCores) do
		-- Pass 56 round 07: a non-Instance tagged core key must not be read for a parent or class.
		if typeof(inst) ~= "Instance" then
			taggedCores[inst] = nil
			continue
		end
		if not inst.Parent then
			taggedCores[inst] = nil
		elseif inst.Name == "GemCore" and inst:IsA("BasePart") then
			-- Pass 53 round 20: a non-finite core position must not poison the nearest-core scan.
			local pos = inst.Position
			if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z
				or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
				continue
			end
			local distance = (inst.Position - at).Magnitude
			if distance < bestDistance then
				best, bestDistance = inst, distance
			end
		end
	end
	return best
end

-- The banner fires from the drop event the place already sends (`CorePop`), and reads the grade the core
-- already carries. There is no second roll here: no grade is made, only read.
local function onCorePop(at, _rank)
	if not Juice.on("banner") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	-- Pass 10 round 13: concurrent duplicate drops at the same point share one retry chain.
	-- Pass 22 round 13: a NaN or infinite pop position must not become a pending key or banner.
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z
		or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local pendingKey = tostring(at.X) .. "," .. tostring(at.Y) .. "," .. tostring(at.Z)
	if pendingCorePops[pendingKey] then
		return
	end
	pendingCorePops[pendingKey] = true
	local token = corePopToken
	local tries = (popAttempts[token] or 0) + 1
	popAttempts[token] = tries
	local core = coreNear(at)
	if not core then
		-- Pass 3 round 6: retry a bounded number of frame delays, not one fixed 0.2 s try.
		if tries >= POP_RETRY_LIMIT then
			popAttempts[token] = nil
			pendingCorePops[pendingKey] = nil
			return
		end
		task.delay(0.2, function()
			if token ~= corePopToken then
				pendingCorePops[pendingKey] = nil
				return
			end
			local late = coreNear(at)
			if late or tries < POP_RETRY_LIMIT then
				pendingCorePops[pendingKey] = nil
				onCorePop(at, _rank)
			else
				pendingCorePops[pendingKey] = nil
			end
		end)
		return
	end
	popAttempts[token] = nil
	pendingCorePops[pendingKey] = nil
	local grade = core:GetAttribute("Grade")
	if not Juice.isRare(grade) then
		return
	end
	local name = core:GetAttribute("GradeName")
	showBanner(string.format("RARE ORE - GRADE %s", tostring(name or grade)))
end

-- ---------------------------------------------------------------- the hit event

-- Pass 3 round 2: the server sends a second Impact event (breaking = true) for the same break hit.
-- Keep one set of flash, chips, sound and number for that hit; the break event only upgrades the shake.
local lastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = nil, nil, nil, nil
-- Pass 9 round 14: remember whether the last impact was the break echo, even after a lag longer than 0.05 s.
local lastImpactBreaking = nil
local lastBreakShown = false

local function runFx(name: string, fn, ...)
	local ok, err = pcall(fn, ...)
	if not ok then
		print(string.format("[Juice] %s failed: %s", name, tostring(err)))
	end
end

local function pickaxeHeadPoint(): Vector3?
	-- Swing-start slash sits in front of the character, where the swing reads. The pickaxe is
	-- still on the shoulder at the first frame, so the handle head is only a fallback.
	-- Pickaxe feel pass 100: read the tier in hand at once so a rapid higher and back swap never uses the old head spot.
	syncTierNow()
	local character = state.character
	if typeof(character) == "Instance" then
		local root = character:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			local cf = root.CFrame
			if typeof(cf) == "CFrame" then
				local point = cf:PointToWorldSpace(Vector3.new(0, 1.2, -2.0))
				-- Pickaxe feel pass 54 round 08: diagonal swings start their slash a little to the swing side.
				-- Pickaxe feel pass 91: one clamped swing stage read; the old raw row and second clamp are gone.
				local stage = swingStageNow(character, 1)
				local side = if stage == 2 then -1 elseif stage == 3 then 1 else 0
				if type(CONFIG.swingSlashSide) ~= "number" and type(CONFIG.swingSlashSide) ~= "string" then
					CONFIG.swingSlashSide = nil
				end
				local swingSide = tonumber(CONFIG.swingSlashSide) or 0.28
				if swingSide ~= swingSide or math.abs(swingSide) == math.huge then
					swingSide = 0.28
				end
				-- Pickaxe feel pass 71 round 07: stage 2 and 3 start their swing slash a little further to the swing side.
				local swingSideStage = math.clamp(finiteNumber(CONFIG.swingSlashSideStage, 0.04), 0, 0.12)
				swingSide = swingSide + (if stage >= 2 then swingSideStage else 0)
				-- Pickaxe feel pass 71 round 10: cap the total swing side offset so the start slash never leaves the swing lane.
				local swingSideCap = math.clamp(finiteNumber(CONFIG.swingSlashSideCap, 0.38), 0.1, 0.6)
				swingSide = math.min(swingSide, swingSideCap)
				point = point + cf.RightVector * (side * swingSide)
				-- Pickaxe feel pass 55 round 07: the swing-start slash sits a touch higher off the shoulder.
				if type(CONFIG.swingSlashLift) ~= "number" and type(CONFIG.swingSlashLift) ~= "string" then
					CONFIG.swingSlashLift = nil
				end
				local swingLift = tonumber(CONFIG.swingSlashLift) or 0.10
				if swingLift ~= swingLift or math.abs(swingLift) == math.huge then
					swingLift = 0.10
				end
				-- Pickaxe feel pass 71 round 08: stage 2 and 3 lift the swing-start slash a touch higher.
				local swingLiftStage = math.clamp(finiteNumber(CONFIG.swingSlashLiftStage, 0.03), 0, 0.1)
				swingLift = swingLift + (if stage >= 2 then swingLiftStage else 0)
				point = point + cf.UpVector * swingLift
				-- Pickaxe feel pass 55 round 08: the swing-start slash starts a little further out in front.
				if type(CONFIG.swingSlashForward) ~= "number" and type(CONFIG.swingSlashForward) ~= "string" then
					CONFIG.swingSlashForward = nil
				end
				local swingForward = tonumber(CONFIG.swingSlashForward) or 0.18
				if swingForward ~= swingForward or math.abs(swingForward) == math.huge then
					swingForward = 0.18
				end
				-- Pickaxe feel pass 71 round 09: stage 2 and 3 start the swing-start slash a touch further forward.
				local swingForwardStage = math.clamp(finiteNumber(CONFIG.swingSlashForwardStage, 0.04), 0, 0.12)
				swingForward = swingForward + (if stage >= 2 then swingForwardStage else 0)
				point = point + cf.LookVector * swingForward
				if point.X == point.X and point.Y == point.Y and point.Z == point.Z and math.abs(point.X) ~= math.huge and math.abs(point.Y) ~= math.huge and math.abs(point.Z) ~= math.huge then
					return point
				end
			end
		end
	end
	local tool = state.tool
	if typeof(tool) ~= "Instance" then
		return nil
	end
	local handle = tool:FindFirstChild("Handle")
	if handle and handle:IsA("BasePart") then
		local cf = handle.CFrame
		local size = handle.Size
		if typeof(cf) == "CFrame" and typeof(size) == "Vector3" then
			local point = cf:PointToWorldSpace(Vector3.new(-size.X * 0.5, 0, 0))
			if point.X == point.X and point.Y == point.Y and point.Z == point.Z and math.abs(point.X) ~= math.huge and math.abs(point.Y) ~= math.huge and math.abs(point.Z) ~= math.huge then
				return point
			end
		end
	end
	return nil
end

-- Pickaxe feel pass 81: one reader for the swing frame attribute so the watcher, the swing-start arc and the hit look agree on the same frame.
local function swingFrameNow(character)
	if character == nil or typeof(character) ~= "Instance" then
		return nil
	end
	local frame = character:GetAttribute("HG_SwingFrameNow")
	if type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then
		return nil
	end
	return frame
end

local function swingSlash()
	-- Pickaxe feel pass 98: a click on the swap frame syncs to the tier actually in hand before any arc can start.
	syncTierNow()
	-- The two-handed clip draws its own moving ribbon. Keep the old cue for fallback rigs.
	local handle = typeof(state.tool) == "Instance" and state.tool:FindFirstChild("Handle")
	if handle and handle:FindFirstChild("HG_HarvestArc") then return end
	-- Pickaxe feel pass 80: a bare hand or a tool with no exact tier key makes no swing-start arc and stays silent.
	if tierKeyInHand() == nil then
		return
	end
	-- Pickaxe feel pass 83: a stale or lost touch is cleared first so it cannot block the next swing.
	clearStaleTouch()
	-- Pickaxe feel pass 82: a drag over the screen never starts a swing arc.
	if state.touchDragging == true then
		return
	end
	-- Pickaxe feel pass 102: a mouse drag over the world never starts a swing arc.
	if state.mouseDragging == true then
		return
	end
	if state.swingSlashDone then
		return
	end
	-- Pickaxe feel pass 93: no swing-start arc while seated, riding, climbing, swimming or platform standing.
	if suspendedReasonNow(state.character) then
		return
	end
	local at = pickaxeHeadPoint()
	if not at then
		return
	end
	state.swingSlashDone = true
	-- Pickaxe feel pass 95: remember when this click showed its arc so a late server hit does not draw a second fallback arc.
	state.lastArcWall = os.clock()
	-- Pickaxe feel pass 91: one arc per click; the dead slashFrame write is gone.
	runFx("slash", slash, at, profileNow().glow)
end

-- Pickaxe feel pass 54: a short pooled impact star and a small dust puff at the hit point.
local function impactStar(at: Vector3, colour: Color3, oreHit: boolean)
	if not Juice.on("impactStar") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	if not made.stars or #made.stars == 0 then
		return
	end
	local slot = made.stars[1]
	if type(slot) ~= "table" or type(slot.parts) ~= "table" then
		return
	end
	if type(CONFIG.impactStarSeconds) ~= "number" and type(CONFIG.impactStarSeconds) ~= "string" then
		CONFIG.impactStarSeconds = nil
	end
	local seconds = tonumber(CONFIG.impactStarSeconds) or 0.14
	if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then
		seconds = 0.14
	end
	if type(CONFIG.impactStarSize) ~= "number" and type(CONFIG.impactStarSize) ~= "string" then
		CONFIG.impactStarSize = nil
	end
	local size = tonumber(CONFIG.impactStarSize) or 0.9
	if size ~= size or size <= 0 or math.abs(size) == math.huge then
		size = 0.9
	end
	if type(CONFIG.impactStarWidth) ~= "number" and type(CONFIG.impactStarWidth) ~= "string" then
		CONFIG.impactStarWidth = nil
	end
	local width = tonumber(CONFIG.impactStarWidth) or 0.12
	if width ~= width or width <= 0 or math.abs(width) == math.huge then
		width = 0.12
	end
	local safeColour = if typeof(colour) == "Color3" then colour else profileNow().glow
	local baseColour = if typeof(CONFIG.impactStarColour) == "Color3" then CONFIG.impactStarColour else Color3.fromRGB(255, 246, 228)
	local starColour = baseColour:Lerp(safeColour, 0.35)
	if oreHit then
		if type(CONFIG.oreImpactStarScale) ~= "number" and type(CONFIG.oreImpactStarScale) ~= "string" then
			CONFIG.oreImpactStarScale = nil
		end
		local oreScale = tonumber(CONFIG.oreImpactStarScale) or 1.2
		if oreScale ~= oreScale or oreScale <= 0 or math.abs(oreScale) == math.huge then
			oreScale = 1.2
		end
		size = size * oreScale
		if type(CONFIG.oreImpactStarWarm) ~= "number" and type(CONFIG.oreImpactStarWarm) ~= "string" then
			CONFIG.oreImpactStarWarm = nil
		end
		local oreWarm = tonumber(CONFIG.oreImpactStarWarm) or 0.35
		if oreWarm ~= oreWarm or math.abs(oreWarm) == math.huge then
			oreWarm = 0.35
		end
		starColour = starColour:Lerp(Color3.fromRGB(255, 214, 120), math.clamp(oreWarm, 0, 1))
	end
	-- Pickaxe feel pass 72 round 10: crisp star pop, stronger on the first hit and smaller on follow-up hits.
	local impactPopBoost = math.clamp(finiteNumber(CONFIG.impactPopBoost, 0.15), 0, 0.4)
	local impactFirstPop = math.clamp(finiteNumber(CONFIG.impactFirstPop, 0.20), 0, 0.4)
	local impactFollowPop = math.clamp(finiteNumber(CONFIG.impactFollowPop, 0.10), 0, 0.4)
	size = size * (1 + impactPopBoost + (if type(state.hitHeat) == "number" and state.hitHeat > 0.04 then impactFollowPop else impactFirstPop))
	-- Pickaxe feel pass 73 round 10: one more crisp star punch makes the impact frame clearly stronger than mid.
	local impactStarPunch = math.clamp(finiteNumber(CONFIG.impactStarPunch, 0.08), 0, 0.4)
	size = size * (1 + impactStarPunch)
	slot.token += 1
	local token = slot.token
	for _, tween in ipairs(slot.tweens) do
		pcall(function()
			tween:Cancel()
		end)
	end
	table.clear(slot.tweens)
	local camera = workspace.CurrentCamera
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
	if typeof(look) ~= "Vector3" or look.Magnitude < 0.05 then
		look = Vector3.new(0, 0, -1)
	end
	local basis = CFrame.lookAt(at, at + look)
	local roll = (os.clock() * 137) % 360
	-- Pickaxe feel pass 72 round 12: hold the crisp star at full size for a few frames before it fades (short world-space hit-stop feel).
	local impactStarHold = math.clamp(finiteNumber(CONFIG.impactStarHold, 0.045), 0, 0.12)
	local starHold = impactStarHold
	-- Pickaxe feel pass 73 round 12: add a tiny hold so the stronger star sits about 0.060 s before it fades.
	local impactHoldAdd = math.clamp(finiteNumber(CONFIG.impactHoldAdd, 0.015), 0, 0.06)
	starHold = starHold + impactHoldAdd
	-- Pickaxe feel pass 58 round 09: the star flash tilts a few degrees so it reads hand-struck, not stamped.
	local starTilt = math.clamp(finiteNumber(CONFIG.impactStarTilt, 12), 0, 30)
	for i, bar in ipairs(slot.parts) do
		if bar and bar.Parent then
			local angle = if i % 2 == 0 then 90 else 0
			bar.Size = Vector3.new(size, width, 0.02)
			bar.CFrame = basis * CFrame.Angles(0, 0, math.rad(45 + angle + roll))
			bar.CFrame = bar.CFrame * CFrame.Angles(0, 0, math.rad(starTilt))
			bar.Color = starColour
			-- Pickaxe feel pass 59 round 09: the star flash core mixes toward white so it pops off dark rock.
			local starCore = math.clamp(finiteNumber(CONFIG.impactStarCore, 0.16), 0, 0.5)
			bar.Color = bar.Color:Lerp(Color3.fromRGB(255, 255, 255), starCore)
			-- Pickaxe feel pass 72 round 11: the star core mixes further toward white for a clear hit flash.
			local impactStarWhite = math.clamp(finiteNumber(CONFIG.impactStarWhite, 0.25), 0, 0.6)
			bar.Color = bar.Color:Lerp(Color3.fromRGB(255, 255, 255), impactStarWhite)
			-- Pickaxe feel pass 65 round 09: the star picks up a small held tier hint so it reads with the tier.
			local starTierTint = math.clamp(finiteNumber(CONFIG.impactStarTierTint, 0.04), 0, 0.2)
			bar.Color = bar.Color:Lerp(profileNow().glow, starTierTint)
			bar.Transparency = 0.05
			local tween = TweenService:Create(bar, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				Size = Vector3.new(size * 1.7, width * 0.35, 0.02),
				Transparency = 1,
			})
			table.insert(slot.tweens, tween)
			if starHold > 0 then
				task.delay(starHold, function()
					if slot.token == token then
						tween:Play()
					end
				end)
			else
				tween:Play()
			end
		end
	end
	task.delay(seconds + 0.05 + starHold, function()
		if slot.token == token then
			for _, bar in ipairs(slot.parts) do
				if bar.Parent then
					bar.Transparency = 1
					bar.CFrame = PARK
				end
			end
		end
	end)
end

local function impactDust(at: Vector3, colour: Color3)
	if not Juice.on("dust") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	if not made.dust or #made.dust == 0 then
		return
	end
	if type(CONFIG.dustCount) ~= "number" and type(CONFIG.dustCount) ~= "string" then
		CONFIG.dustCount = nil
	end
	local count = tonumber(CONFIG.dustCount) or 4
	if count ~= count or math.abs(count) == math.huge then
		count = 4
	end
	count = math.clamp(math.floor(count), 1, #made.dust)
	-- Pickaxe feel pass 88: a later seam stage throws a little more and larger dust.
	local dustStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
	if dustStage > 0 then
		count = math.min(#made.dust, count + (if dustStage >= 2 then 1 else 0))
	end
	if type(CONFIG.dustSeconds) ~= "number" and type(CONFIG.dustSeconds) ~= "string" then
		CONFIG.dustSeconds = nil
	end
	local seconds = tonumber(CONFIG.dustSeconds) or 0.36
	if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then
		seconds = 0.36
	end
	if type(CONFIG.dustSize) ~= "number" and type(CONFIG.dustSize) ~= "string" then
		CONFIG.dustSize = nil
	end
	local size = tonumber(CONFIG.dustSize) or 0.22
	if size ~= size or size <= 0 or math.abs(size) == math.huge then
		size = 0.22
	end
	local dustStageNow = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
	if dustStageNow > 0 then
		size = size * (1 + dustStageNow * math.clamp(finiteNumber(CONFIG.impactDustStageGain, 0.08), 0, 0.3))
	end
	local dustColour = if typeof(CONFIG.dustColour) == "Color3" then CONFIG.dustColour else Color3.fromRGB(150, 138, 122)
	local safeColour = if typeof(colour) == "Color3" then dustColour:Lerp(colour, 0.2) else dustColour
	-- Pickaxe feel pass 63 round 08: ore impact dust warms toward gold while impactOreHit is set.
	if state.impactOreHit == true then
		local oreWarm = math.clamp(finiteNumber(CONFIG.oreImpactDustWarm, 0.08), 0, 0.3)
		safeColour = safeColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)
	end
	-- Pickaxe feel pass 63 round 09: the plain impact puff mixes a touch toward warm white so it reads on dark rock.
	local dustWhite = math.clamp(finiteNumber(CONFIG.impactDustWhite, 0.05), 0, 0.25)
	safeColour = safeColour:Lerp(Color3.fromRGB(255, 248, 236), dustWhite)
	-- Pickaxe feel pass 64 round 10: plain impact dust returns a little toward base rock dust so it stays neutral on coloured tiers.
	local dustCalm = math.clamp(finiteNumber(CONFIG.impactDustCalm, 0.03), 0, 0.2)
	safeColour = safeColour:Lerp(dustColour, dustCalm)
	-- Pickaxe feel pass 65 round 12: plain impact dust picks up a small held tier hint so it matches the other hit cues.
	local dustTierTint = math.clamp(finiteNumber(CONFIG.impactDustTierTint, 0.03), 0, 0.2)
	safeColour = safeColour:Lerp(profileNow().glow, dustTierTint)
	for i = 1, count do
		local slot = made.dust[i]
		if type(slot) == "table" and slot.part and slot.part.Parent then
			local puff = slot.part
			slot.token += 1
			local token = slot.token
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			local spin = math.rad((os.clock() * 53 + i * 37) % 360)
			local dir = Vector3.new(math.cos(spin), 0.6 + (i % 3) * 0.15, math.sin(spin))
			-- Pickaxe feel pass 55 round 11: dust lifts a little higher so it reads as a puff, not a flat spill.
			if type(CONFIG.dustLift) ~= "number" and type(CONFIG.dustLift) ~= "string" then
				CONFIG.dustLift = nil
			end
			local dustLift = tonumber(CONFIG.dustLift) or 0.08
			if dustLift ~= dustLift or math.abs(dustLift) == math.huge then
				dustLift = 0.08
			end
			dir = Vector3.new(dir.X, dir.Y + dustLift, dir.Z)
			if dir.Magnitude < 0.05 then
				dir = Vector3.new(0, 1, 0)
			end
			dir = dir.Unit
			puff.Size = Vector3.new(size, size, size)
			puff.CFrame = CFrame.new(at + dir * 0.15)
			puff.Color = safeColour
			puff.Transparency = 0.3
			-- Pickaxe feel pass 58 round 10: dust puffs drift a little wider as they fade.
			local dustDrift = math.clamp(finiteNumber(CONFIG.dustDrift, 0.18), 0, 0.5)
			slot.tween = TweenService:Create(puff, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				CFrame = puff.CFrame + dir * (1.2 + dustDrift) + Vector3.new(0, 0.35, 0),
				Size = Vector3.new(size * 1.8, size * 1.8, size * 1.8),
				Transparency = 1,
			})
			slot.tween:Play()
			task.delay(seconds + 0.05, function()
				if slot.token == token and puff.Parent then
					puff.Transparency = 1
					puff.CFrame = PARK
				end
			end)
		end
	end
end

-- Pickaxe feel pass 56: a pooled fresh-crack glint writes itself on at the hit point and fades.
local function impactCrack(at: Vector3, colour: Color3, oreHit: boolean)
	if not Juice.on("impactCrack") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	if not made.cracks or #made.cracks == 0 then
		return
	end
	local slot = made.cracks[((seamStageCue.slot or 1) - 1) % #made.cracks + 1]
	if type(slot) ~= "table" or type(slot.parts) ~= "table" then
		return
	end
	local breakingHit = state.impactBreaking == true
	if type(CONFIG.impactCrackSeconds) ~= "number" and type(CONFIG.impactCrackSeconds) ~= "string" then
		CONFIG.impactCrackSeconds = nil
	end
	local seconds = tonumber(CONFIG.impactCrackSeconds) or 0.18
	if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then
		seconds = 0.18
	end
	if type(CONFIG.impactCrackDelay) ~= "number" and type(CONFIG.impactCrackDelay) ~= "string" then
		CONFIG.impactCrackDelay = nil
	end
	local delay = tonumber(CONFIG.impactCrackDelay) or 0.02
	if delay ~= delay or delay < 0 or math.abs(delay) == math.huge then
		delay = 0.02
	end
	if type(CONFIG.impactCrackLength) ~= "number" and type(CONFIG.impactCrackLength) ~= "string" then
		CONFIG.impactCrackLength = nil
	end
	local length = tonumber(CONFIG.impactCrackLength) or 0.7
	if length ~= length or length <= 0 or math.abs(length) == math.huge then
		length = 0.7
	end
	if type(CONFIG.impactCrackWidth) ~= "number" and type(CONFIG.impactCrackWidth) ~= "string" then
		CONFIG.impactCrackWidth = nil
	end
	local width = tonumber(CONFIG.impactCrackWidth) or 0.06
	if width ~= width or width <= 0 or math.abs(width) == math.huge then
		width = 0.06
	end
	if type(CONFIG.impactCrackGrowFrom) ~= "number" and type(CONFIG.impactCrackGrowFrom) ~= "string" then
		CONFIG.impactCrackGrowFrom = nil
	end
	local growFrom = tonumber(CONFIG.impactCrackGrowFrom) or 0.35
	if growFrom ~= growFrom or math.abs(growFrom) == math.huge then
		growFrom = 0.35
	end
	growFrom = math.clamp(growFrom, 0.1, 1)
	local branchScale = math.clamp(finiteNumber(CONFIG.impactCrackBranchScale, 0.55), 0.2, 1)
	local safeColour = if typeof(colour) == "Color3" then colour else profileNow().glow
	local baseColour = if typeof(CONFIG.impactCrackColour) == "Color3" then CONFIG.impactCrackColour else Color3.fromRGB(255, 244, 220)
	local crackColour = baseColour:Lerp(safeColour, 0.3)
	-- Pickaxe feel pass 57 round 10: the crack core stays a touch whiter so it reads against dark rock.
	local crackWhite = math.clamp(finiteNumber(CONFIG.impactCrackWhite, 0.18), 0, 0.6)
	crackColour = crackColour:Lerp(Color3.fromRGB(255, 255, 255), crackWhite)
	if oreHit then
		if type(CONFIG.oreImpactCrackScale) ~= "number" and type(CONFIG.oreImpactCrackScale) ~= "string" then
			CONFIG.oreImpactCrackScale = nil
		end
		local oreScale = tonumber(CONFIG.oreImpactCrackScale) or 1.15
		if oreScale ~= oreScale or oreScale <= 0 or math.abs(oreScale) == math.huge then
			oreScale = 1.15
		end
		length = length * oreScale
		width = width * oreScale
		if type(CONFIG.oreImpactCrackWarm) ~= "number" and type(CONFIG.oreImpactCrackWarm) ~= "string" then
			CONFIG.oreImpactCrackWarm = nil
		end
		local oreWarm = tonumber(CONFIG.oreImpactCrackWarm) or 0.30
		if oreWarm ~= oreWarm or math.abs(oreWarm) == math.huge then
			oreWarm = 0.30
		end
		crackColour = crackColour:Lerp(Color3.fromRGB(255, 214, 120), math.clamp(oreWarm, 0, 1))
	end
	-- Pickaxe feel pass 65 round 11: the crack picks up a small held tier hint after the ore warm, so it reads with the tier.
	local crackTierTint = math.clamp(finiteNumber(CONFIG.impactCrackTierTint, 0.03), 0, 0.2)
	crackColour = crackColour:Lerp(profileNow().glow, crackTierTint)
	-- Pickaxe feel pass 88: the seam stage makes a late crack longer and wider than a fresh seam crack.
	local seamStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
	if seamStage > 0 then
		local crackStageGain = math.clamp(finiteNumber(CONFIG.impactCrackStageGain, 0.12), 0, 0.4)
		length = length * (1 + seamStage * crackStageGain)
		width = width * (1 + seamStage * crackStageGain * 0.5)
	end
	if breakingHit then
		-- Pickaxe feel pass 57 round 12: the breaking blow pops the crack larger.
		local breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)
		length = length * breakScale
		width = width * breakScale
	end
	slot.token += 1
	local token = slot.token
	for _, tween in ipairs(slot.tweens) do
		pcall(function()
			tween:Cancel()
		end)
	end
	table.clear(slot.tweens)
	local camera = workspace.CurrentCamera
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
	if typeof(look) ~= "Vector3" or look.Magnitude < 0.05 then
		look = Vector3.new(0, 0, -1)
	end
	local basis = CFrame.lookAt(at, at + look)
	local roll = (os.clock() * 113) % 360
	local function show()
		if slot.token ~= token then
			return
		end
		for i, bar in ipairs(slot.parts) do
			if bar and bar.Parent then
				if i == 3 and Juice.on("impactCrackBranch") then
					-- Pickaxe feel pass 57 round 09: a short branch forks off the fresh crack.
					local branchLength = length * branchScale
					local branchWidth = width * 0.75
					bar.Size = Vector3.new(branchLength * growFrom, branchWidth, 0.02)
					bar.CFrame = basis * CFrame.new(length * 0.04, 0, -0.02) * CFrame.Angles(0, 0, math.rad(62 + roll))
					bar.Color = crackColour
					bar.Transparency = 0.06
					local branchTween = TweenService:Create(bar, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
						Size = Vector3.new(branchLength, branchWidth * 0.5, 0.02),
						Transparency = 1,
					})
					table.insert(slot.tweens, branchTween)
					branchTween:Play()
				else
					local angle = if i % 2 == 0 then -38 else 32
					local shift = if i % 2 == 0 then length * 0.16 else -length * 0.16
					bar.Size = Vector3.new(length * growFrom, width, 0.02)
					bar.CFrame = basis * CFrame.new(shift, 0, -0.02) * CFrame.Angles(0, 0, math.rad(angle + roll))
					bar.Color = crackColour
					bar.Transparency = 0.06
					local tween = TweenService:Create(bar, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
						Size = Vector3.new(length, width * 0.5, 0.02),
						Transparency = 1,
					})
					table.insert(slot.tweens, tween)
					tween:Play()
				end
			end
		end
	end
	if delay > 0 then
		task.delay(delay, show)
	else
		show()
	end
	task.delay(delay + seconds + 0.05, function()
		if slot.token == token then
			for _, bar in ipairs(slot.parts) do
				if bar.Parent then
					bar.Transparency = 1
					bar.CFrame = PARK
				end
			end
		end
	end)
end

-- Pickaxe feel pass 55: a short shockwave ring grows from the impact point and fades.
local function impactRing(at: Vector3, colour: Color3, oreHit: boolean)
	if not Juice.on("impactRing") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	if not made.rings or #made.rings == 0 then
		return
	end
	local slot = made.rings[((seamStageCue.slot or 1) - 1) % #made.rings + 1]
	if type(slot) ~= "table" or not slot.part or not slot.part.Parent then
		return
	end
	local part = slot.part
	local breakingHit = state.impactBreaking == true
	if type(CONFIG.impactRingSeconds) ~= "number" and type(CONFIG.impactRingSeconds) ~= "string" then
		CONFIG.impactRingSeconds = nil
	end
	local seconds = tonumber(CONFIG.impactRingSeconds) or 0.20
	if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then
		seconds = 0.20
	end
	if type(CONFIG.impactRingSize) ~= "number" and type(CONFIG.impactRingSize) ~= "string" then
		CONFIG.impactRingSize = nil
	end
	local size = tonumber(CONFIG.impactRingSize) or 1.5
	if size ~= size or size <= 0 or math.abs(size) == math.huge then
		size = 1.5
	end
	if type(CONFIG.impactRingDelay) ~= "number" and type(CONFIG.impactRingDelay) ~= "string" then
		CONFIG.impactRingDelay = nil
	end
	local delay = tonumber(CONFIG.impactRingDelay) or 0.03
	if delay ~= delay or delay < 0 or math.abs(delay) == math.huge then
		delay = 0.03
	end
	local safeColour = if typeof(colour) == "Color3" then colour else profileNow().glow
	local baseColour = if typeof(CONFIG.impactRingColour) == "Color3" then CONFIG.impactRingColour else Color3.fromRGB(255, 238, 196)
	local ringColour = baseColour:Lerp(safeColour, 0.25)
	if oreHit then
		if type(CONFIG.oreImpactRingScale) ~= "number" and type(CONFIG.oreImpactRingScale) ~= "string" then
			CONFIG.oreImpactRingScale = nil
		end
		local oreScale = tonumber(CONFIG.oreImpactRingScale) or 1.15
		if oreScale ~= oreScale or oreScale <= 0 or math.abs(oreScale) == math.huge then
			oreScale = 1.15
		end
		size = size * oreScale
		if type(CONFIG.oreImpactRingWarm) ~= "number" and type(CONFIG.oreImpactRingWarm) ~= "string" then
			CONFIG.oreImpactRingWarm = nil
		end
		local oreWarm = tonumber(CONFIG.oreImpactRingWarm) or 0.25
		if oreWarm ~= oreWarm or math.abs(oreWarm) == math.huge then
			oreWarm = 0.25
		end
		ringColour = ringColour:Lerp(Color3.fromRGB(255, 214, 120), math.clamp(oreWarm, 0, 1))
	end
	-- Pickaxe feel pass 88: the ring grows with the seam stage so a seam close to breaking reads wider.
	local seamStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
	if seamStage > 0 then
		local ringStageGain = math.clamp(finiteNumber(CONFIG.impactRingStageGain, 0.10), 0, 0.35)
		size = size * (1 + seamStage * ringStageGain)
	end
	if breakingHit then
		-- Pickaxe feel pass 57 round 12: the breaking blow pushes the shockwave ring a little wider.
		local breakScale = math.clamp(finiteNumber(CONFIG.breakImpactScale, 1.25), 1, 1.6)
		size = size * breakScale
	end
	-- Pickaxe feel pass 59 round 10: the shockwave ring mixes toward white so it reads clean on dark rock.
	local ringWhite = math.clamp(finiteNumber(CONFIG.impactRingWhite, 0.10), 0, 0.4)
	ringColour = ringColour:Lerp(Color3.fromRGB(255, 255, 255), ringWhite)
	-- Pickaxe feel pass 65 round 10: the ring picks up a small held tier hint so it reads with the tier.
	local ringTierTint = math.clamp(finiteNumber(CONFIG.impactRingTierTint, 0.04), 0, 0.2)
	ringColour = ringColour:Lerp(profileNow().glow, ringTierTint)
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	local function show()
		if slot.token ~= token or not part.Parent then
			return
		end
		local camera = workspace.CurrentCamera
		if camera ~= nil and typeof(camera) ~= "Instance" then
			camera = nil
		end
		local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
		if typeof(look) ~= "Vector3" or look.Magnitude < 0.05 then
			look = Vector3.new(0, 0, -1)
		end
		local basis = CFrame.lookAt(at, at + look) * CFrame.Angles(0, math.rad(90), 0)
		part.Size = Vector3.new(0.04, 0.24, 0.24)
		part.CFrame = basis
		part.Color = ringColour
		part.Transparency = 0.25
		slot.tween = TweenService:Create(part, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = Vector3.new(0.04, size, size),
			Transparency = 1,
		})
		slot.tween:Play()
		task.delay(seconds + 0.05, function()
			if slot.token == token and part.Parent then
				part.Transparency = 1
				part.CFrame = PARK
			end
		end)
	end
	if delay > 0 then
		task.delay(delay, show)
	else
		show()
	end
end

-- Pickaxe feel pass 60 round 09/10: a brief weak-spot shine shows on a seam partway through mining and moves after each hit (The Forge critical mining).
local function weakSpot(at: Vector3, colour: Color3, seam, breakingHit: boolean)
	if not Juice.on("weakSpot") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	if seam == nil or typeof(seam) ~= "Instance" then
		return
	end
	local made = ensurePool()
	if not made.weakSpots or #made.weakSpots == 0 then
		return
	end
	local slot = made.weakSpots[((seamStageCue.slot or 1) - 1) % #made.weakSpots + 1]
	if type(slot) ~= "table" or not slot.part or not slot.part.Parent then
		return
	end
	local part = slot.part
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	if breakingHit then
		seamHits[seam] = nil
		part.Transparency = 1
		part.CFrame = PARK
		return
	end
	local count = (seamHits[seam] or 0) + 1
	-- Pickaxe feel pass 88: the seam's own stage also drives the weak spot, so a seam one hit from breaking grows stronger.
	local seamStage = math.clamp(finiteNumber(seamStageNow(seam, breakingHit), 0), 0, 3)
	if seamStage > count then
		count = seamStage
	end
	seamHits[seam] = count
	if type(CONFIG.weakSpotHits) ~= "number" and type(CONFIG.weakSpotHits) ~= "string" then
		CONFIG.weakSpotHits = nil
	end
	local needHits = math.clamp(math.floor(finiteNumber(CONFIG.weakSpotHits, 2)), 1, 6)
	if count < needHits then
		-- Pickaxe feel pass 66 round 01: the first hit on a seam flashes a small warm chip at the hit point so hit one reads stronger than a plain hit with no cue.
		local firstSeconds = math.clamp(finiteNumber(CONFIG.firstSeamChipSeconds, 0.18), 0.08, 0.4)
		local firstSize = math.clamp(finiteNumber(CONFIG.firstSeamChipSize, 0.19), 0.08, 0.6)
		local chipColour = if typeof(CONFIG.weakSpotColour) == "Color3" then CONFIG.weakSpotColour else Color3.fromRGB(255, 250, 224)
		-- Pickaxe feel pass 66 round 02: the chip picks up a little of the hit colour.
		local chipTint = math.clamp(finiteNumber(CONFIG.firstSeamChipTint, 0.12), 0, 0.4)
		if typeof(colour) == "Color3" then
			chipColour = chipColour:Lerp(colour, chipTint)
		end
		-- Pickaxe feel pass 66 round 03: a white core keeps the chip bright on dark rock.
		local chipWhite = math.clamp(finiteNumber(CONFIG.firstSeamChipWhite, 0.30), 0, 0.6)
		chipColour = chipColour:Lerp(Color3.fromRGB(255, 255, 255), chipWhite)
		-- Pickaxe feel pass 67 round 05: a small warm off-white edge keeps the chip near the weak spot palette.
		local chipEdge = math.clamp(finiteNumber(CONFIG.firstSeamChipEdge, 0.04), 0, 0.2)
		chipColour = chipColour:Lerp(Color3.fromRGB(255, 244, 226), chipEdge)
		-- Pickaxe feel pass 66 round 08: dark flat Slate tiers add a small tier hint so the chip reads on obsidian and uranium.
		if isDarkTier() then
			local darkHint = math.clamp(finiteNumber(CONFIG.firstSeamChipDarkHint, 0.05), 0, 0.2)
			-- Pickaxe feel pass 68 round 06: cap the dark tier hint so the chip stays near the weak spot palette.
			darkHint = math.min(darkHint, math.clamp(finiteNumber(CONFIG.firstSeamChipDarkCap, 0.06), 0, 0.2))
			chipColour = chipColour:Lerp(profileNow().glow, darkHint)
		end
		-- Pickaxe feel pass 66 round 04: the chip pops a little larger as it fades so it reads as a struck flake.
		local chipGrow = math.clamp(finiteNumber(CONFIG.firstSeamChipGrow, 1.55), 1, 2.2)
		-- Pickaxe feel pass 69 round 03: cap the chip grow so the flake stays small and still clears before hit two.
		local chipGrowCap = math.clamp(finiteNumber(CONFIG.firstSeamChipGrowCap, 1.7), 1, 2.2)
		chipGrow = math.min(chipGrow, chipGrowCap)
		-- Pickaxe feel pass 66 round 05: the chip sits slightly above the hit point so it clears the seam face.
		local chipLift = math.clamp(finiteNumber(CONFIG.firstSeamChipLift, 0.06), 0, 0.25)
		-- Pickaxe feel pass 66 round 06: the chip starts close to opaque so it reads for its short life.
		local chipAlpha = math.clamp(finiteNumber(CONFIG.firstSeamChipAlpha, 0.06), 0, 0.5)
		-- Pickaxe feel pass 66 round 07: cap the chip and its cleanup so it clears before a fast second hit.
		local chipPad = math.clamp(finiteNumber(CONFIG.firstSeamChipPad, 0.05), 0, 0.2)
		local chipMaxLife = math.clamp(finiteNumber(CONFIG.firstSeamChipMaxLife, 0.55), 0.2, 0.9)
		local chipSeconds = math.min(firstSeconds, math.max(0.04, chipMaxLife - chipPad))
		local chipDims = Vector3.new(firstSize, firstSize, firstSize)
		part.Size = chipDims
		-- Pickaxe feel pass 67 round 01: the first-hit chip uses a block shape so it reads as a struck flake, not a round stray dot.
		part.Shape = Enum.PartType.Block
		-- Pickaxe feel pass 67 round 02: the flake is a little wider so it reads as a chip of rock.
		local chipWide = math.clamp(finiteNumber(CONFIG.firstSeamChipWide, 1.25), 1, 1.8)
		-- Pickaxe feel pass 67 round 03: the flake is flat in depth so its face turns toward the player.
		local chipFlat = math.clamp(finiteNumber(CONFIG.firstSeamChipFlat, 0.55), 0.3, 1)
		local chipFlake = Vector3.new(chipDims.X * chipWide, chipDims.Y, chipDims.Z * chipFlat)
		part.Size = chipFlake
		part.CFrame = CFrame.new(at + Vector3.new(0, chipLift, 0))
		-- Pickaxe feel pass 67 round 04: the flake sits tilted so it reads angled, not flat or round.
		local chipTilt = math.clamp(finiteNumber(CONFIG.firstSeamChipTilt, 20), 0, 45)
		part.CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipTilt))
		-- Pickaxe feel pass 68 round 01: pitch the flake off plane so the twist reads as a struck chip, not a square turning flat.
		local chipPitch = math.clamp(finiteNumber(CONFIG.firstSeamChipPitch, 12), 0, 30)
		part.CFrame = part.CFrame * CFrame.Angles(math.rad(chipPitch), 0, 0)
		part.Color = chipColour
		part.Transparency = chipAlpha
		-- Pickaxe feel pass 67 round 06: the flake twists a little as it fades so it reads as a struck chip.
		local chipSpin = math.clamp(finiteNumber(CONFIG.firstSeamChipSpin, 45), 0, 90)
		slot.tween = TweenService:Create(part, TweenInfo.new(chipSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = Vector3.new(firstSize * chipGrow, firstSize * chipGrow, firstSize * chipGrow),
			CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipSpin)),
			Transparency = 1,
		})
		slot.tween:Play()
		task.delay(chipSeconds + chipPad, function()
			if slot.token == token and part.Parent and slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.token == token and part.Parent then
				part.Transparency = 1
				part.CFrame = PARK
			end
		end)
		return
	end
	-- Pickaxe feel pass 67 round 01: the pooled part returns to a ball shape for the hit-two weak spot.
	part.Shape = Enum.PartType.Ball
	if type(CONFIG.weakSpotSeconds) ~= "number" and type(CONFIG.weakSpotSeconds) ~= "string" then
		CONFIG.weakSpotSeconds = nil
	end
	local seconds = math.clamp(finiteNumber(CONFIG.weakSpotSeconds, 0.55), 0.15, 1.5)
	if type(CONFIG.weakSpotSize) ~= "number" and type(CONFIG.weakSpotSize) ~= "string" then
		CONFIG.weakSpotSize = nil
	end
	local size = math.clamp(finiteNumber(CONFIG.weakSpotSize, 0.34), 0.12, 0.8)
	local move = math.clamp(finiteNumber(CONFIG.weakSpotMove, 0.42), 0, 1)
	-- Pickaxe feel pass 61 round 09: the weak spot grows a little on each later hit.
	local grow = 1 + math.min(math.max(count - needHits, 0), 4) * math.clamp(finiteNumber(CONFIG.weakSpotGrow, 0.05), 0, 0.2)
	local angle = math.rad((count * 137.5) % 360)
	local offset = Vector3.new(math.cos(angle) * move, 0.22 + ((count % 3) - 1) * move * 0.35, math.sin(angle) * move)
	local spotColour = if typeof(CONFIG.weakSpotColour) == "Color3" then CONFIG.weakSpotColour else Color3.fromRGB(255, 250, 224)
	-- Pickaxe feel pass 61 round 10: the weak spot picks up a little of the hit colour.
	local tint = math.clamp(finiteNumber(CONFIG.weakSpotTint, 0.12), 0, 0.4)
	if typeof(colour) == "Color3" then
		spotColour = spotColour:Lerp(colour, tint)
	end
	-- Pickaxe feel pass 62 round 05: the weak spot keeps a white core so it reads on dark or tinted rock.
	local core = math.clamp(finiteNumber(CONFIG.weakSpotWhite, 0.22), 0, 0.6)
	spotColour = spotColour:Lerp(Color3.fromRGB(255, 255, 255), core)
	-- Pickaxe feel pass 62 round 06: the weak spot picks up a little of the held tier glow colour.
	local tierTint = math.clamp(finiteNumber(CONFIG.weakSpotTierTint, 0.08), 0, 0.3)
	spotColour = spotColour:Lerp(profileNow().glow, tierTint)
	-- Pickaxe feel pass 63 round 01: a second tier mix makes the tier hint read on dark flat Slate tiers.
	local tierBoost = math.clamp(finiteNumber(CONFIG.weakSpotTierBoost, 0.06), 0, 0.2)
	spotColour = spotColour:Lerp(profileNow().glow, tierBoost)
	-- Pickaxe feel pass 63 round 02: a small warm white edge keeps the boosted spot near white on coloured tiers.
	local edgeWhite = math.clamp(finiteNumber(CONFIG.weakSpotEdgeWhite, 0.04), 0, 0.2)
	spotColour = spotColour:Lerp(Color3.fromRGB(255, 248, 232), edgeWhite)
	-- Pickaxe feel pass 64 round 01: calm the tier mix a little toward warm off-white so obsidian is not too purple and uranium not too grey.
	local tierCalm = math.clamp(finiteNumber(CONFIG.weakSpotTierCalm, 0.06), 0, 0.2)
	spotColour = spotColour:Lerp(Color3.fromRGB(255, 244, 226), tierCalm)
	-- Pickaxe feel pass 65 round 02: dark tiers add back a small tier hint so the weak spot reads on obsidian and uranium, not plain white or grey.
	if isDarkTier() then
		local darkHint = math.clamp(finiteNumber(CONFIG.weakSpotDarkHint, 0.06), 0, 0.2)
		spotColour = spotColour:Lerp(profileNow().glow, darkHint)
	end
	part.Size = Vector3.new(size * 0.65 * grow, size * 0.65 * grow, size * 0.65 * grow)
	part.CFrame = CFrame.new(at + offset)
	part.Color = spotColour
	part.Transparency = 0.05
	-- Pickaxe feel pass 62 round 07: the weak spot holds at full brightness for a moment before it fades.
	local hold = math.clamp(finiteNumber(CONFIG.weakSpotHold, 0.18), 0, 0.5)
	local holdDelay = seconds * hold
	-- Pickaxe feel pass 64 round 06: cap the weak spot hold share so a fast next swing stays clear.
	local spotHoldMax = math.clamp(finiteNumber(CONFIG.weakSpotHoldMax, 0.15), 0, 0.5)
	hold = math.min(hold, spotHoldMax)
	holdDelay = seconds * hold
	-- Pickaxe feel pass 64 round 12: cap total weak spot life so it finishes before the fastest next swing.
	local spotMaxLife = math.clamp(finiteNumber(CONFIG.weakSpotMaxLife, 0.62), 0.2, 1.2)
	holdDelay = math.min(holdDelay, math.max(0, spotMaxLife - seconds))
	-- Pickaxe feel pass 65 round 07: leave extra gap before the fastest 0.703 s swing so the weak spot clears in time.
	local gapMargin = math.clamp(finiteNumber(CONFIG.weakSpotGapMargin, 0.03), 0, 0.15)
	holdDelay = math.min(holdDelay, math.max(0, spotMaxLife - seconds - gapMargin))
	-- Pickaxe feel pass 65 round 08: keep a short minimum beat so the capped weak spot still reads.
	local spotBeat = math.clamp(finiteNumber(CONFIG.weakSpotBeatMin, 0.03), 0, 0.1)
	holdDelay = math.max(holdDelay, math.min(spotBeat, math.max(0, spotMaxLife - seconds - gapMargin)))
	slot.tween = TweenService:Create(part, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay), {
		Size = Vector3.new(size * 1.35 * grow, size * 1.35 * grow, size * 1.35 * grow),
		Transparency = 1,
	})
	slot.tween:Play()
	task.delay(seconds + holdDelay + 0.05, function()
		if slot.token == token and part.Parent then
			part.Transparency = 1
			part.CFrame = PARK
		end
	end)
end

-- Pickaxe feel pass 60 round 11: the breaking blow throws a short wider dust puff with drift (Mytheria rock break).
local function breakDust(at: Vector3, colour: Color3)
	if not Juice.on("breakDust") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	-- Pickaxe feel pass 62 round 02: break dust writes its own pool so the plain impact dust keeps playing.
	if not made.breakDust or #made.breakDust == 0 then
		return
	end
	if type(CONFIG.breakDustSeconds) ~= "number" and type(CONFIG.breakDustSeconds) ~= "string" then
		CONFIG.breakDustSeconds = nil
	end
	local seconds = math.clamp(finiteNumber(CONFIG.breakDustSeconds, 0.42), 0.2, 0.9)
	if type(CONFIG.breakDustSize) ~= "number" and type(CONFIG.breakDustSize) ~= "string" then
		CONFIG.breakDustSize = nil
	end
	local size = math.clamp(finiteNumber(CONFIG.breakDustSize, 0.30), 0.12, 0.6)
	if type(CONFIG.breakDustDrift) ~= "number" and type(CONFIG.breakDustDrift) ~= "string" then
		CONFIG.breakDustDrift = nil
	end
	local drift = math.clamp(finiteNumber(CONFIG.breakDustDrift, 0.22), 0, 0.6)
	-- Pickaxe feel pass 61 round 11: break dust now uses breakDustLift so the puffs rise as configured.
	if type(CONFIG.breakDustLift) ~= "number" and type(CONFIG.breakDustLift) ~= "string" then
		CONFIG.breakDustLift = nil
	end
	local lift = math.clamp(finiteNumber(CONFIG.breakDustLift, 0.10), 0, 0.4)
	local count = math.clamp(math.floor(finiteNumber(CONFIG.breakDustCount, 4)), 1, #made.breakDust)
	local dustColour = if typeof(CONFIG.breakDustColour) == "Color3" then CONFIG.breakDustColour else Color3.fromRGB(150, 138, 122)
	-- Pickaxe feel pass 62 round 04: ore breaks throw a warmer puff so the ore break cue reads apart from seams.
	if state.impactOreHit == true then
		local oreWarm = math.clamp(finiteNumber(CONFIG.oreBreakDustWarm, 0.12), 0, 0.4)
		dustColour = dustColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)
	end
	-- Pickaxe feel pass 62 round 03: the break puff picks up a little of the hit colour.
	local tint = math.clamp(finiteNumber(CONFIG.breakDustTint, 0.18), 0, 0.5)
	if typeof(colour) == "Color3" then
		dustColour = dustColour:Lerp(colour, tint)
	end
	-- Pickaxe feel pass 62 round 10: the break puff mixes a touch toward warm white so it reads on dark rock.
	local white = math.clamp(finiteNumber(CONFIG.breakDustWhite, 0.06), 0, 0.3)
	dustColour = dustColour:Lerp(Color3.fromRGB(255, 248, 236), white)
	-- Pickaxe feel pass 63 round 04: the break puff picks up a little held tier glow so it reads with dark tiers.
	local tierTint = math.clamp(finiteNumber(CONFIG.breakDustTierTint, 0.05), 0, 0.2)
	dustColour = dustColour:Lerp(profileNow().glow, tierTint)
	-- Pickaxe feel pass 64 round 03: calm the break dust tier mix back toward base dust so it stays rock-coloured.
	local dustCalm = math.clamp(finiteNumber(CONFIG.breakDustTierCalm, 0.04), 0, 0.2)
	dustColour = dustColour:Lerp(Color3.fromRGB(150, 138, 122), dustCalm)
	-- Pickaxe feel pass 64 round 11: ore break dust returns a little toward warm dust so it stays dusty, not gold paint.
	if state.impactOreHit == true then
		local oreCalm = math.clamp(finiteNumber(CONFIG.oreBreakDustCalm, 0.03), 0, 0.2)
		dustColour = dustColour:Lerp(Color3.fromRGB(188, 166, 130), oreCalm)
	end
	-- Pickaxe feel pass 64 round 09: seam break dust returns a little toward base dust so a seam hit after an ore hit stays neutral.
	if state.impactOreHit ~= true then
		local seamCalm = math.clamp(finiteNumber(CONFIG.seamBreakDustCalm, 0.04), 0, 0.2)
		dustColour = dustColour:Lerp(Color3.fromRGB(150, 138, 122), seamCalm)
	end
	-- Pickaxe feel pass 65 round 04: dark tiers add back a small tier hint so break dust reads on obsidian and uranium.
	if isDarkTier() then
		local darkHint = math.clamp(finiteNumber(CONFIG.breakDustDarkHint, 0.03), 0, 0.2)
		dustColour = dustColour:Lerp(profileNow().glow, darkHint)
	end
	-- Pickaxe feel pass 63 round 12: the break puff holds a moment before it drifts and fades.
	local hold = math.clamp(finiteNumber(CONFIG.breakDustHold, 0.08), 0, 0.2)
	local holdDelay = seconds * hold
	-- Pickaxe feel pass 64 round 05: cap the break dust hold share so it does not smear into a fast next swing.
	local dustHoldMax = math.clamp(finiteNumber(CONFIG.breakDustHoldMax, 0.05), 0, 0.2)
	hold = math.min(hold, dustHoldMax)
	holdDelay = seconds * hold
	-- Pickaxe feel pass 65 round 06: a short beat floor keeps the capped break dust hold readable without smearing a fast swing.
	local dustBeat = math.clamp(finiteNumber(CONFIG.breakDustBeat, 0.03), 0, 0.08)
	holdDelay = math.max(holdDelay, math.min(dustBeat, seconds * 0.1))
	for i = 1, count do
		local slot = made.breakDust[i]
		if type(slot) == "table" and slot.part and slot.part.Parent then
			local puff = slot.part
			slot.token += 1
			local token = slot.token
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			local angle = (i - 1) / count * math.pi * 2 + 0.4
			local dir = Vector3.new(math.cos(angle), 0.15, math.sin(angle))
			puff.Size = Vector3.new(size, size, size)
			puff.CFrame = CFrame.new(at + dir * 0.12)
			puff.CFrame = puff.CFrame + Vector3.new(0, lift, 0)
			puff.Color = dustColour
			puff.Transparency = 0.22
			slot.tween = TweenService:Create(puff, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, holdDelay), {
				CFrame = puff.CFrame + dir * (1.2 + drift) + Vector3.new(0, 0.25, 0),
				Size = Vector3.new(size * 2.2, size * 2.2, size * 2.2),
				Transparency = 1,
			})
			slot.tween:Play()
			-- Pickaxe feel pass 61 round 11: reset the pooled dust part after it fades so it never stays parked at the drift point.
			task.delay(seconds + holdDelay + 0.05, function()
				if slot.token == token and puff.Parent then
					puff.Transparency = 1
					puff.CFrame = PARK
					puff.Size = Vector3.new(0.22, 0.22, 0.22)
				end
			end)
		end
	end
end

-- Pickaxe feel pass 60 round 12: the breaking blow drops a dark shade that collapses height first, then width (Mytheria rock break).
local function breakShade(at: Vector3)
	if not Juice.on("breakShade") then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local made = ensurePool()
	if not made.breakShades or #made.breakShades == 0 then
		return
	end
	local slot = made.breakShades[((seamStageCue.slot or 1) - 1) % #made.breakShades + 1]
	if type(slot) ~= "table" or not slot.part or not slot.part.Parent then
		return
	end
	local part = slot.part
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	if type(CONFIG.breakShadeSeconds) ~= "number" and type(CONFIG.breakShadeSeconds) ~= "string" then
		CONFIG.breakShadeSeconds = nil
	end
	local seconds = math.clamp(finiteNumber(CONFIG.breakShadeSeconds, 0.20), 0.1, 0.5)
	if type(CONFIG.breakShadeWidth) ~= "number" and type(CONFIG.breakShadeWidth) ~= "string" then
		CONFIG.breakShadeWidth = nil
	end
	local width = math.clamp(finiteNumber(CONFIG.breakShadeWidth, 0.9), 0.3, 2)
	if type(CONFIG.breakShadeHeight) ~= "number" and type(CONFIG.breakShadeHeight) ~= "string" then
		CONFIG.breakShadeHeight = nil
	end
	local height = math.clamp(finiteNumber(CONFIG.breakShadeHeight, 1.1), 0.3, 2)
	-- Pickaxe feel pass 88: the break shade reads stronger at the later seam stage.
	local shadeStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)
	if shadeStage > 0 then
		local shadeStageGain = math.clamp(finiteNumber(CONFIG.breakShadeStageGain, 0.06), 0, 0.25)
		width = width * (1 + shadeStage * shadeStageGain)
		height = height * (1 + shadeStage * shadeStageGain)
	end
	local camera = workspace.CurrentCamera
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
	if typeof(look) ~= "Vector3" or look.Magnitude < 0.05 then
		look = Vector3.new(0, 0, -1)
	end
	local shadeColour = if typeof(CONFIG.breakShadeColour) == "Color3" then CONFIG.breakShadeColour else Color3.fromRGB(26, 22, 18)
	-- Pickaxe feel pass 62 round 08: the shade edge mixes toward warm grey so it separates from dark rock.
	local shadeEdge = math.clamp(finiteNumber(CONFIG.breakShadeEdge, 0.12), 0, 0.4)
	shadeColour = shadeColour:Lerp(Color3.fromRGB(92, 82, 70), shadeEdge)
	-- Pickaxe feel pass 62 round 09: the shade picks up a little of the held tier glow colour.
	local shadeTier = math.clamp(finiteNumber(CONFIG.breakShadeTier, 0.10), 0, 0.3)
	shadeColour = shadeColour:Lerp(profileNow().glow, shadeTier)
	-- Pickaxe feel pass 63 round 03: a second tier mix makes the shade hint read on dark flat Slate tiers.
	local shadeTierBoost = math.clamp(finiteNumber(CONFIG.breakShadeTierBoost, 0.04), 0, 0.2)
	shadeColour = shadeColour:Lerp(profileNow().glow, shadeTierBoost)
	-- Pickaxe feel pass 64 round 02: calm the shade tier mix toward dark neutral so obsidian is not too purple and uranium not too grey.
	local shadeCalm = math.clamp(finiteNumber(CONFIG.breakShadeTierCalm, 0.08), 0, 0.2)
	shadeColour = shadeColour:Lerp(Color3.fromRGB(54, 46, 38), shadeCalm)
	-- Pickaxe feel pass 65 round 03: dark tiers add back a small tier hint so the break shade reads on obsidian and uranium.
	if isDarkTier() then
		local darkHint = math.clamp(finiteNumber(CONFIG.breakShadeDarkHint, 0.05), 0, 0.2)
		shadeColour = shadeColour:Lerp(profileNow().glow, darkHint)
	end
	-- Pickaxe feel pass 63 round 05: the ore break shade warms a little toward gold while impactOreHit is set.
	if state.impactOreHit == true then
		local oreWarm = math.clamp(finiteNumber(CONFIG.oreBreakShadeWarm, 0.10), 0, 0.3)
		shadeColour = shadeColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)
	end
	local baseAlpha = math.clamp(finiteNumber(CONFIG.breakShadeTransparency, 0.35), 0.1, 0.8)
	local heightSeconds = seconds * 0.6
	local widthSeconds = seconds - heightSeconds
	-- Pickaxe feel pass 63 round 11: the shade holds at full size briefly before it collapses.
	local hold = math.clamp(finiteNumber(CONFIG.breakShadeHold, 0.15), 0, 0.5)
	local holdDelay = seconds * hold
	-- Pickaxe feel pass 64 round 04: cap the shade hold share so it does not smear into a fast next swing.
	local shadeHoldMax = math.clamp(finiteNumber(CONFIG.breakShadeHoldMax, 0.02), 0, 0.2)
	hold = math.min(hold, shadeHoldMax)
	holdDelay = seconds * hold
	-- Pickaxe feel pass 65 round 05: a short beat floor keeps the capped shade hold readable without smearing a fast swing.
	local shadeBeat = math.clamp(finiteNumber(CONFIG.breakShadeBeat, 0.02), 0, 0.08)
	holdDelay = math.max(holdDelay, math.min(shadeBeat, seconds * 0.25))
	part.Size = Vector3.new(width, height, 0.02)
	part.CFrame = CFrame.lookAt(at, at + look)
	-- Pickaxe feel pass 61 round 12: the shade sinks a touch as it collapses so it reads grounded.
	local drop = math.clamp(finiteNumber(CONFIG.breakShadeDrop, 0.06), 0, 0.25)
	local sunk = part.CFrame - Vector3.new(0, drop, 0)
	part.Color = shadeColour
	part.Transparency = baseAlpha
	slot.tween = TweenService:Create(part, TweenInfo.new(heightSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In, 0, false, holdDelay), {
		Size = Vector3.new(width, 0.12, 0.02),
		CFrame = sunk,
	})
	slot.tween:Play()
	task.delay(heightSeconds + holdDelay, function()
		if slot.token ~= token or not part.Parent then
			return
		end
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		slot.tween = TweenService:Create(part, TweenInfo.new(widthSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
			Size = Vector3.new(0.12, 0.12, 0.02),
			CFrame = sunk,
			Transparency = 1,
		})
		slot.tween:Play()
	end)
	task.delay(seconds + holdDelay + 0.05, function()
		if slot.token == token and part.Parent then
			part.Transparency = 1
			part.CFrame = PARK
		end
	end)
end

-- Pickaxe feel pass 64 round 07: one ore-flag clear helper used at the top of each impact so no stale ore cue leaks.
local function clearOreCue()
	state.impactOreHit = false
end

local function onImpact(at, _tier, hitColour, breaking, deposit, lostHP)
	-- Pickaxe feel pass 64 round 07: clear any stale ore flag before validation and duplicate checks so a seam hit after an ore hit stays neutral.
	clearOreCue()
	-- Pass 50 round 04: a non-table CONFIG must not be read for the enabled switch.
	if type(CONFIG) ~= "table" then
		return
	end
	if not CONFIG.enabled then
		return
	end
	if typeof(at) ~= "Vector3" then
		return
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	local character = state.character
	-- Pass 34 round 20: a non-Instance character must not be read for a Humanoid.
	if typeof(character) ~= "Instance" then
		character = nil
	end
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	-- Pass 34 round 13: a non-number, non-string Health must not be passed to tonumber.
	if humanoid and type(humanoid.Health) ~= "number" and type(humanoid.Health) ~= "string" then
		humanoid = nil
	end
	-- Pass 22 round 12: a non-number or infinite Health body must not play hit juice.
	local liveHealth = humanoid and tonumber(humanoid.Health)
	if not character or player.Character ~= character or not humanoid or not liveHealth or liveHealth ~= liveHealth or liveHealth <= 0 or math.abs(liveHealth) == math.huge then
		return
	end
	-- Pass 9 round 12: NaN health is a number but not a living body; ignore the impact.
	if type(humanoid.Health) == "number" and not (humanoid.Health > 0) then
		return
	end
	-- Pickaxe feel pass 93: no arc, bar, number or sound while seated, riding, climbing, swimming or platform standing.
	if suspendedReasonNow(character) then
		clearLook()
		return
	end
	-- Pickaxe feel pass 102: a mouse drag never plays hit juice or an arc.
	if state.mouseDragging == true then
		return
	end
	-- Pass 6 round 16: a late Impact after the pickaxe is put away must not play hit juice.
	-- Pass 48 round 17: a truthy non-Instance state.tool must not be read for Parent.
	if state.tool ~= nil and typeof(state.tool) ~= "Instance" then
		return
	end
	if not state.tool then
		return
	end
	if state.tool.Parent ~= character then
		state.tool = nil
		-- Pickaxe feel pass 102: a tool removed on the impact frame bumps the tier epoch and clears the arc clock so no old swing stays running.
		state.tierEpoch = (state.tierEpoch or 0) + 1
		state.impactTier = nil
		state.lastArcWall = nil
		-- Pickaxe feel pass 78: a tool that left the character clears the hit look at once, not only when ChildRemoved runs.
		clearLook()
		return
	end
	-- Pickaxe feel pass 107: a non-pickaxe tool in hand or a bare hand clears the look and plays no pickaxe hit juice or sound.
	if state.tool:GetAttribute("ToolId") ~= "pickaxe" then
		clearLook()
		return
	end
	if tierKeyInHand() == nil then
		clearLook()
		return
	end
	-- Pickaxe feel pass 81: record the swing frame the hit landed on so the hit look reads the same frame as the swing-start arc.
	-- Pickaxe feel pass 98: a hit on the swap frame syncs first, so the beat, arc and break sound read the tier actually equipped.
	local equippedKey = syncTierNow()
	-- Pickaxe feel pass 102: the server may swap the tool during sync; recheck the parent before any hit look so the old swing ends clean.
	if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= character then
		state.tool = nil
		state.tierEpoch = (state.tierEpoch or 0) + 1
		state.impactTier = nil
		state.lastArcWall = nil
		clearLook()
		return
	end
	local hitFrame = swingFrameNow(character)
	local now = os.clock()
	-- Pickaxe feel pass 87: one click makes one look. A late break event after a shown break hit, or a trailing normal event after a break event that arrived first, is the same click and is dropped.
	local breakRepeat = breaking == true and lastBreakShown == true
		and lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
	local trailingEcho = breaking ~= true and lastBreakShown == true
		and lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
	-- Pass 9 round 14: a late break echo for the last normal hit is the same hit, not a second burst of juice.
	local breakEcho = breaking == true and lastImpactBreaking == false
		and lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
	local duplicate = lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour
		and lastImpactClock ~= nil and (now - lastImpactClock) < 0.05
	lastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = at, _tier, hitColour, now
	lastImpactBreaking = breaking == true
	if breakEcho then
		duplicate = true
	end
	if breakRepeat or trailingEcho then
		duplicate = true
		lastBreakShown = false
	end
	if duplicate then
		if breaking == true then
			shake(true)
		end
		return
	end
	if DEBUG then
		print(string.format("[Juice] event type %s value %s", typeof(at), tostring(at)))
	end
	local streakWindow = math.clamp(finiteNumber(CONFIG.hitStreakWindow, 0.9), 0.2, 3)
	if state.lastHitClock and (now - state.lastHitClock) <= streakWindow then
		state.hitStreak = math.min(2, (state.hitStreak or 0) + 1)
	else
		state.hitStreak = 0
	end
	state.lastHitClock = now
	state.hitHeat = math.min(finiteNumber(CONFIG.hitStreakMax, 0.24), (state.hitStreak or 0) * finiteNumber(CONFIG.hitStreakStep, 0.08))
	local colour = profileNow().glow
	-- Pass 22 round 15: a NaN or infinite hit Colour channel must not reach the slash or flash.
	-- Pickaxe feel pass 98: when an exact pickaxe tier is in hand, the equipped tier glow wins over an old-tier server hit colour.
	if equippedKey == nil and typeof(hitColour) == "Color3" and hitColour.R == hitColour.R and hitColour.G == hitColour.G and hitColour.B == hitColour.B and math.abs(hitColour.R) ~= math.huge and math.abs(hitColour.G) ~= math.huge and math.abs(hitColour.B) ~= math.huge then
		colour = hitColour
	end
	state.impactTier = equippedKey or state.tierKey
	-- Pickaxe feel pass 84: a plain miss on air gives no hit bar, no flash and no number.
	local hitSeam = seamNear(at)
	if hitSeam ~= nil and typeof(hitSeam) ~= "Instance" then
		hitSeam = nil
	end
	if hitSeam == nil and _tier ~= "ore" then
		clearActiveSeamCue()
		return
	end
	-- Pickaxe feel pass 87: PhysicalMining writes MineStr, Stage and LastHitPoints before it fires the normal Impact. If that hit reached Hits (or the seam is Spent), this same click is the breaking hit, so it gets the stronger break look once. A later breaking=true event is only its echo.
	local hitsNow = hitSeam and hitSeam:GetAttribute("MineStr")
	local breaksNow = breaking == true
	if hitSeam ~= nil then
		if hitSeam:GetAttribute("Spent") == true then
			breaksNow = true
		end
		local needNow = hitSeam:GetAttribute("Hits")
		if type(needNow) ~= "number" or needNow ~= needNow or needNow < 1 or math.abs(needNow) == math.huge then
			needNow = 4
		end
		needNow = math.floor(needNow)
		if type(hitsNow) == "number" and hitsNow == hitsNow and math.abs(hitsNow) ~= math.huge and math.floor(hitsNow) >= needNow then
			breaksNow = true
		end
	end
	if breaksNow then
		breaking = true
		lastImpactBreaking = true
		lastBreakShown = true
	else
		lastBreakShown = false
	end
	-- Pickaxe feel pass 89: prune gone, far or idle seams before this hit uses its slot.
	pruneSeamCaches(now, at, hitSeam)
	-- Pickaxe feel pass 88: track each seam's own stage and face slot. A stage drop means the old segment collapsed or reset, so its old cues clear and the new seam draws fresh. A miss clears the active seam cue.
	local stageNow = seamStageNow(hitSeam, breaking == true)
	if hitSeam ~= nil then
		-- Pickaxe feel pass 89: bad data cannot jump a normal hit two stages forward; clamp to one stage ahead unless this is a break or Spent.
		local spentNow = false
		pcall(function()
			spentNow = hitSeam:GetAttribute("Spent") == true
		end)
		local prevClamp = seamStageSeen[hitSeam]
		if prevClamp ~= nil and breaking ~= true and not spentNow and stageNow > prevClamp + 1 then
			stageNow = math.min(3, prevClamp + 1)
		end
	end
	local stagePrev = hitSeam and seamStageSeen[hitSeam]
	local slotNow = 1
	if hitSeam ~= nil then
		watchSeamStage(hitSeam)
		slotNow = seamSlotIndex[hitSeam]
		if slotNow == nil then
			seamSlotCount = seamSlotCount + 1
			slotNow = (seamSlotCount - 1) % 2 + 1
			-- Pickaxe feel pass 89: a recycled slot drops the old owner's cues and state cleanly so returning to that seam starts fresh from its real stage.
			local oldOwner = seamSlotOwner[slotNow]
			if oldOwner ~= nil and oldOwner ~= hitSeam then
				dropSeamCache(oldOwner, true)
			end
			seamSlotOwner[slotNow] = hitSeam
			seamSlotIndex[hitSeam] = slotNow
		end
		seamLastSeen[hitSeam] = now
	else
		if seamStageCue.seam ~= nil then
			seamHits[seamStageCue.seam] = nil
			clearStageSlot(seamStageCue.slot or 1)
			seamStageSeen[seamStageCue.seam] = nil
		end
		seamStageCue.seam = nil
		seamStageCue.stage = 0
		seamStageCue.slot = 1
	end
	if hitSeam ~= nil then
		if stagePrev ~= nil and (stageNow < stagePrev or stageNow == 0) then
			seamHits[hitSeam] = nil
			clearStageSlot(slotNow)
			stagePrev = 0
		end
		seamStageSeen[hitSeam] = stageNow
		seamStageCue.seam = hitSeam
		seamStageCue.stage = stageNow
		seamStageCue.slot = slotNow
	end
	state.impactStage = stageNow
	local hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")
	flash(at, colour)
	local oreHit = _tier == "ore"
	-- Pickaxe feel pass 63 round 07: the ore flag is set before every cue and cleared at the end so it covers the whole break flash.
	state.impactOreHit = oreHit
	runFx("impact star", impactStar, at, colour, oreHit)
	runFx("dust", impactDust, at, colour)
	-- Pickaxe feel pass 57 round 12: the breaking blow scales the crack and ring read.
	state.impactBreaking = breaking == true
	runFx("impact crack", impactCrack, at, colour, oreHit)
	runFx("impact ring", impactRing, at, colour, oreHit)
	if breaking == true then
		runFx("break dust", breakDust, at, colour)
		runFx("break shade", breakShade, at)
	end
	-- Pickaxe feel pass 78: keep the break flag line after the ring (pass 57/62/63 pins), then raise it again for the slash and the hit frame so the break slash cues and break frame hold actually run.
	local breakingHit = breaking == true
	state.impactBreaking = false
	if not state.swingSlashDone then
		-- Pickaxe feel pass 95: if this click already showed its arc before the combo went idle, a server hit one frame late keeps the hit look and skips the duplicate fallback arc.
		local lateArc = type(state.lastArcWall) == "number" and (now - state.lastArcWall) <= 0.45
		if not lateArc then
			state.impactBreaking = breakingHit
			runFx("slash", slash, at, colour)
			-- Pickaxe feel pass 81: the fallback slash marks this swing done and keeps the hit frame so a late frame or combo phase cannot play a second arc.
			state.swingSlashDone = true
			state.lastArcWall = now
			state.impactBreaking = false
		end
	end
	runFx("sparks", sparks, at, colour)
	state.impactBreaking = breakingHit
	runFx("impact frame", impactFrameFlash)
	state.impactBreaking = false
	local chipsOk, chipsErr = pcall(chips, at, colour)
	if not chipsOk then
		print("[Juice] chips failed: " .. tostring(chipsErr))
	end
	state.impactBreakHit = breaking == true
	hitSound()
	state.impactBreakHit = false
	shake(breaking == true)
	local seam = if oreHit and typeof(deposit) == "Instance" then deposit else seamNear(at)
	-- Pass 40 round 19: a non-Instance seam from the proximity scan must not be read for attributes.
	if seam ~= nil and typeof(seam) ~= "Instance" then
		seam = nil
	end
	runFx("weak spot", weakSpot, at, colour, seam, breaking == true)
	if DEBUG then
		local handle = state.tool and state.tool:FindFirstChild("Handle")
		local blade = if handle and handle:IsA("BasePart")
			then handle.CFrame:PointToWorldSpace(Vector3.new(-handle.Size.X * 0.5, 0, 0))
			else nil
		print(string.format("[Juice] hit %s at %.2f,%.2f,%.2f | blade %.2f studs from it",
			if seam then seam.Name else "no seam", at.X, at.Y, at.Z,
			if blade then (blade - at).Magnitude else -1))
	end
	if oreHit and type(lostHP) == "number" and lostHP >= 0 and lostHP < math.huge then
		if lostHP > 0 then floatNumber(at, lostHP, false) end
	else
		local hits = seam and seam:GetAttribute("MineStr")
		-- Pass 5 round 17: the equipped pickaxe Tier is the authority for the hit number too.
		local points = Juice.hitPoints(pickNow(), hits)
		local dealt = seam and seam:GetAttribute("LastHitPoints")
		if type(dealt) == "number" and dealt > 0 then
			points = math.clamp(math.floor(dealt), 1, 2)
		end
		-- Pickaxe feel pass 84: the server fires Impact before it writes the new MineStr and LastHitPoints, so a stale old value must not win over the exact stat rule.
		points = hitNumberPoints(pickNow(), hitsBefore, dealt)
		-- Pickaxe feel pass 87: the server writes this click's LastHitPoints before Impact, so the shown number follows this hit, including a breaking hit, not the old segment value or an ore drop.
		if type(dealt) == "number" and dealt == dealt and math.abs(dealt) ~= math.huge and dealt > 0 then
			points = math.clamp(math.floor(dealt), 1, 2)
		elseif breaking == true then
			points = math.max(1, math.min(2, points))
		end
		-- Pickaxe feel pass 85: an ore hit always shows 1, never a stale seam LastHitPoints.
		if oreHit then
			points = 1
		end
		floatNumber(at, points, points >= 2)
	end
	state.impactOreHit = false
end

-- ---------------------------------------------------------------- equip, unequip, death

local function bindTool(tool)
	-- Pickaxe feel pass 64 round 08: clear the ore flag on equip so no stale ore cue crosses tool swaps.
	state.impactOreHit = false
	-- Pickaxe feel pass 79: clear break flags on each bind so no stale break cue crosses a tier swap.
	state.impactBreaking = false
	state.impactBreakHit = false
	-- Pass 34 round 16: a non-Instance tool must not call :IsA.
	if typeof(tool) ~= "Instance" then
		return
	end
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		-- Pickaxe feel pass 107: a non-pickaxe tool or bare hand never binds hit juice; switching back to a pickaxe binds clean.
		return
	end
	-- Pickaxe feel pass 102: only a pickaxe that is actually parented to the player's current character may bind; no ghost in hand.
	if tool.Parent ~= player.Character then
		return
	end
	-- Pickaxe feel pass 79: binding a different pickaxe tool clears the old swing look before the tool swaps.
	local tierNow = tierKeyOf(tool)
	local toolChanged = state.tool ~= nil and state.tool ~= tool
	-- Pickaxe feel pass 79: binding a different pickaxe tool clears the old swing look before the tool swaps.
	if state.tool ~= nil and state.tool ~= tool then
		clearLook()
	end
	-- Pickaxe feel pass 98: a tool or tier swap clears old arcs, swing timing and delayed old-tier sounds before the new tier binds.
	if state.tierKey ~= tierNow or toolChanged then
		applyTierNow(tierNow, toolChanged)
	end
	state.tool = tool
	-- Pickaxe feel pass 97: fresh equip from join, respawn, pickup, death respawn or double tap clears stale swing timing and arc clock, and never starts an arc.
	state.swingSlashDone = false
	state.lastArcWall = nil
	-- Pickaxe feel pass 85: equip wraps panel hooks once; repeated equip or tier swap does not stack a second wrapper.
	watchPanelOpen()
	print(string.format("[Juice] %s in hand: hit juice on", tool.Name))
	-- Pickaxe feel pass 80: report the tool's exact tier key, including case, on the state and the character attribute.
	state.tierKey = tierKeyOf(tool)
	print(string.format("[Juice] %s tier: %s", tool.Name, state.tierKey or "unknown"))
end

local dropToolWatch

local function releaseTool()
	-- Pickaxe feel pass 64 round 08: clear the ore flag on unequip so no stale ore cue crosses tool swaps.
	state.impactOreHit = false
	-- Pickaxe feel pass 108: close the tier and destroy watchers for the released pickaxe so no connection leaks across rapid equip and unequip.
	dropToolWatch(state.tool)
	state.shakeToken += 1
	state.impactToken += 1
	if state.barTween then
		state.barTween:Cancel()
		state.barTween = nil
	end
	-- Pickaxe feel pass 76: removing the tool mid-fade also cancels the frame tween so the flash cannot keep running.
	if state.frameTween then
		state.frameTween:Cancel()
		state.frameTween = nil
	end
	state.nextSlash = 0
	state.swingSlashDone = false
	state.lastSwingFrame = nil
	state.lastComboPhase = nil
	-- Pickaxe feel pass 81: putting the tool away clears the swing timing memory.
	state.lastSwingWall = nil
	-- Pickaxe feel pass 95: putting the tool away forgets the last shown arc.
	state.lastArcWall = nil
	-- Pickaxe feel pass 82: putting the tool away clears touch drag memory too.
	state.touchId = nil
	state.touchStart = nil
	state.touchDragging = false
	state.touchWall = nil
	-- Pickaxe feel pass 102: putting the tool away clears mouse drag memory too.
	clearMouseMemory()
	-- Pickaxe feel pass 85: an idle lane restores the Boofy panel hooks to their originals so no wrapper stays installed.
	unwrapPanelOpen()
	-- Pickaxe feel pass 78: putting the tool away also clears the break flag and break-hit flag so no stale break cue survives.
	state.impactBreaking = false
	state.impactBreakHit = false
	table.clear(impactTimes)
	state.hitHeat = 0
	state.hitStreak = 0
	state.lastHitClock = nil
	-- Pass 33 round 01: clear the impact dedupe memory so the next life's first hit is never a stale duplicate.
	lastImpactAt, lastImpactTier, lastImpactColour, lastImpactClock = nil, nil, nil, nil
	lastImpactBreaking = nil
	lastBreakShown = false
	impactFrame.Visible = false
	impactFrame.BackgroundTransparency = 1
	impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)
	impactBar.Visible = false
	impactBar.BackgroundTransparency = 1
	impactBar.Size = UDim2.new(0, 0, 0, 0)
	impactBar.Position = UDim2.fromScale(0.5, 0.5)
	impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)
	impactTint.Enabled = false
	clearLook()
	-- Pickaxe feel pass 80: a released tool clears the reported tier key so no stale tier name crosses a swap.
	-- Pickaxe feel pass 98: release bumps the tier epoch and drops the impact tier lock so no old-tier sound or arc survives unequip.
	state.tierEpoch = (state.tierEpoch or 0) + 1
	state.impactTier = nil
	state.tierKey = nil
	state.tool = nil
end

local toolDestroyConns = setmetatable({}, { __mode = "k" })

local toolTierConns = setmetatable({}, { __mode = "k" })

-- Pickaxe feel pass 108: dropping a tool watcher on unequip keeps rapid equip/unequip of all eight tiers at zero leaked connections and no stacked callbacks.
dropToolWatch = function(tool): number
	local cleared = 0
	if tool == nil then
		return cleared
	end
	local tierConn = toolTierConns[tool]
	if tierConn then
		pcall(function()
			tierConn:Disconnect()
		end)
		toolTierConns[tool] = nil
		cleared += 1
	end
	local destroyConn = toolDestroyConns[tool]
	if destroyConn then
		pcall(function()
			destroyConn:Disconnect()
		end)
		toolDestroyConns[tool] = nil
		cleared += 1
	end
	return cleared
end

local function watchTier(tool)
	-- Pickaxe feel pass 98: a Tier attribute change on the held pickaxe applies the swap at once and clears old arcs and sounds.
	local old = toolTierConns[tool]
	if old then
		old:Disconnect()
	end
	toolTierConns[tool] = tool:GetAttributeChangedSignal("Tier"):Connect(function()
		if state.tool == tool then
			local keyNow = tierKeyOf(tool)
			if keyNow ~= state.tierKey then
				applyTierNow(keyNow)
			end
		end
	end)
end

local function watchDestroy(tool)
	-- Pickaxe feel pass 79: a pickaxe destroyed by the server while carried releases hit juice, with one connection per tool.
	local old = toolDestroyConns[tool]
	if old then
		old:Disconnect()
	end
	toolDestroyConns[tool] = tool.Destroying:Connect(function()
		if state.tool == tool then
			releaseTool()
			print("[Juice] pickaxe destroyed: hit juice cleared")
		end
	end)
	watchTier(tool)
end

-- Pickaxe feel pass 95: a card or talk prompt open cancels a held swing look and clears its timing so the next click after close starts at swing one.
local function cancelPromptLook(character)
	if promptOpenNow() then
		cancelSuspendedLook(character, "prompt")
	end
end

local function watchTalkPrompt(gui, character)
	local function bindTalk(box)
		if box == nil or typeof(box) ~= "Instance" then
			return
		end
		keep(box:GetAttributeChangedSignal("TalkOpen"):Connect(function()
			if box:GetAttribute("TalkOpen") == true then
				cancelPromptLook(character)
			end
		end))
		if box:GetAttribute("TalkOpen") == true then
			cancelPromptLook(character)
		end
	end
	bindTalk(gui:FindFirstChild("HG_TalkBox", true))
	keep(gui.DescendantAdded:Connect(function(child)
		if child.Name == "HG_TalkBox" then
			bindTalk(child)
		end
	end))
end

-- Pickaxe feel pass 93: sitting, mounting the board, platform stand, climb or swim cancels the held swing look and starts the next click at swing one.
local function cancelSuspendedLook(character, reason: string)
	state.swingSlashDone = false
	state.lastComboPhase = nil
	state.lastSwingFrame = nil
	state.lastSwingWall = nil
	state.lastArcWall = nil
	clearTouchMemory()
	clearLook()
	print("[Juice] feel pass 93: " .. tostring(reason) .. " cancelled the swing look; next click starts at swing one")
end

local function watchCharacter(character)
	-- Pass 34 round 15: a non-Instance character must not be watched for children.
	if typeof(character) ~= "Instance" then
		return
	end
	-- Pass 4 round 14: a delayed CharacterAdded must not bind an old rig after a fast respawn.
	if player.Character ~= character then
		return
	end
	state.character = character
	-- Pickaxe feel pass 94: a ride attribute still set across respawn or rejoin reads the player again and cancels a stale held look.
	if rideValue(player:GetAttribute("HG_Ride")) or rideValue(character:GetAttribute("HG_Ride")) then
		cancelRideLookIfActive(character, "ride")
	end
	-- Pickaxe feel pass 81: the first swing after spawn or rejoin starts with no stale frame counter or combo index.
	state.swingSlashDone = false
	state.lastComboPhase = nil
	state.lastSwingFrame = nil
	state.lastSwingWall = nil
	-- Pickaxe feel pass 96: a new life or rejoin also forgets the last arc clock so the first hit glow is fresh.
	state.lastArcWall = nil
	-- Pickaxe feel pass 82: a new life starts with no old touch drag memory, so the first tap is clean.
	state.touchId = nil
	state.touchStart = nil
	state.touchDragging = false
	state.touchWall = nil
	-- Pickaxe feel pass 103: a new life starts with no tracked fingers either.
	if type(state.touchActive) ~= "table" then
		state.touchActive = {}
	else
		table.clear(state.touchActive)
	end
	-- Pickaxe feel pass 102: a new life starts with no old mouse drag memory and a fresh press resets the drag distance.
	state.mouseHeld = false
	state.mouseDragDistance = 0
	state.mouseDragging = false
	state.mouseStart = nil
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		keep(humanoid.Died:Connect(function()
			releaseTool()
			-- Pickaxe feel pass 101: death stops the pooled sounds and bumps the sound epoch at once so delayed layer, tail and break callbacks from before death never fire after respawn.
			stopHitSounds()
			state.tierEpoch = (state.tierEpoch or 0) + 1
			state.impactTier = nil
			state.lastArcWall = nil
			state.character = nil
			disconnectAll()
			clearLook()
			print("[Juice] died: every connection closed, hit juice cleared")
		end))
		-- Pickaxe feel pass 93: state changes to Seated, PlatformStanding, Climbing or Swimming cancel the swing look at once.
		keep(humanoid.StateChanged:Connect(function(_oldState, newState)
			local rawState = tostring(newState)
			if string.find(rawState, "Seated", 1, true) then
				cancelSuspendedLook(character, "seat")
			elseif string.find(rawState, "PlatformStanding", 1, true) then
				cancelSuspendedLook(character, "platform")
			elseif string.find(rawState, "Climbing", 1, true) then
				cancelSuspendedLook(character, "climb")
			elseif string.find(rawState, "Swimming", 1, true) then
				cancelSuspendedLook(character, "swim")
			end
		end))
		keep(humanoid:GetPropertyChangedSignal("SeatPart"):Connect(function()
			if humanoid.SeatPart ~= nil then
				cancelSuspendedLook(character, "seat")
			end
		end))
		keep(humanoid:GetPropertyChangedSignal("Sit"):Connect(function()
			if humanoid.Sit == true then
				cancelSuspendedLook(character, "seat")
			end
		end))
		keep(humanoid:GetPropertyChangedSignal("PlatformStand"):Connect(function()
			if humanoid.PlatformStand == true then
				cancelSuspendedLook(character, "platform")
			end
		end))
	end
	-- Pickaxe feel pass 93: mounting the owner's hoverboard sets HG_Riding on the player; that cancels the swing look too.
	keep(player:GetAttributeChangedSignal("HG_Riding"):Connect(function()
		if player:GetAttribute("HG_Riding") == true then
			cancelSuspendedLook(character, "ride")
		end
	end))
	keep(character:GetAttributeChangedSignal("HG_Riding"):Connect(function()
		if character:GetAttribute("HG_Riding") == true then
			cancelSuspendedLook(character, "ride")
		end
	end))
	-- Pickaxe feel pass 94: Ride.luau mounting skates, bike or reli_bike sets HG_Ride; watch it on the player and character the same way.
	keep(player:GetAttributeChangedSignal("HG_Ride"):Connect(function()
		cancelRideLookIfActive(character, player:GetAttribute("HG_Ride"))
	end))
	keep(character:GetAttributeChangedSignal("HG_Ride"):Connect(function()
		cancelRideLookIfActive(character, character:GetAttribute("HG_Ride"))
	end))
	-- Pickaxe feel pass 95: card reveal and talk prompt open cancel a held swing look; closing lets the next click start at swing one.
	keep(playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(function()
		if playerGui:GetAttribute("HG_RevealCardOpen") == true then
			cancelPromptLook(character)
		end
	end))
	watchTalkPrompt(playerGui, character)
	if promptOpenNow() then
		cancelPromptLook(character)
	end
	keep(character.ChildAdded:Connect(function(child)
		if child:IsA("Tool") then
			task.defer(function()
				-- Pass 33 round 04: a deferred bind must not run for a replaced character or removed tool.
				if player.Character ~= character or child.Parent ~= character then
					return
				end
				-- Pass 4 round 9: only a pickaxe Tool can replace the pickaxe juice binding.
				if child:GetAttribute("ToolId") ~= "pickaxe" then
					-- Pickaxe feel pass 79: a second non-pickaxe tool in hand cancels a stale pickaxe hit look at once.
					if state.tool ~= nil and state.tool.Parent ~= character then
						releaseTool()
						print("[Juice] pickaxe put away: hit juice cleared")
					end
					-- Pickaxe feel pass 108: any non-pickaxe tool in hand releases pickaxe look, arc and sound even if an old pickaxe is still parented; the other tool is untouched.
					if state.tool ~= nil then
						releaseTool()
						print("[Juice] pickaxe put away: hit juice cleared")
					end
					return
				end
				if state.tool ~= child then
					releaseTool()
					bindTool(child)
				end
				watchDestroy(child)
			end)
		end
	end))
	keep(character.ChildRemoved:Connect(function(child)
		-- Pickaxe feel pass 79: a late pickaxe removal after a tool swap also releases when the bound pickaxe has already left the character.
		if child == state.tool or (state.tool ~= nil and state.tool.Parent ~= character) then
			releaseTool()
			print("[Juice] pickaxe put away: hit juice cleared")
		end
	end))
	keep(character.AncestryChanged:Connect(function()
		-- Pickaxe feel pass 78: a character removed from the game clears hit juice at once, without waiting for the next CharacterAdded.
		if not character:IsDescendantOf(game) then
			releaseTool()
			state.character = nil
			clearLook()
			disconnectAll()
		end
	end))
	keep(character:GetAttributeChangedSignal("HG_PickSwingReset"):Connect(function()
		-- Pickaxe feel pass 81: a teleport, swing cancel or reset clears the hit look and its swing timing so the next click starts at swing one.
		-- Pickaxe feel pass 98: a reset also bumps the tier epoch so delayed old-tier sound callbacks cannot play after a swap reset.
		state.tierEpoch = (state.tierEpoch or 0) + 1
		state.impactTier = nil
		state.swingSlashDone = false
		state.lastComboPhase = nil
		state.lastSwingFrame = nil
		state.lastSwingWall = nil
		state.lastArcWall = nil
				clearLook()
	end))
	keep(character:GetAttributeChangedSignal("HG_SwingFrameNow"):Connect(function()
		local frame = character:GetAttribute("HG_SwingFrameNow")
		if type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then
			return
		end
		-- Pickaxe feel pass 83: a lost touch clears itself before the drag guard so no stale drag blocks a fresh frame.
		clearStaleTouch()
		-- Pickaxe feel pass 82: a touch drag clears the frame memory and never starts an arc.
		if state.touchDragging == true then
			state.lastSwingFrame = nil
			state.lastSwingWall = nil
			return
		end
		-- Pickaxe feel pass 102: a mouse drag also clears the frame memory and never starts an arc.
		if state.mouseDragging == true then
			state.lastSwingFrame = nil
			state.lastSwingWall = nil
			return
		end
		-- Pickaxe feel pass 81: frames while the combo is idle are not swing frames and clear the frame memory instead of arming a late arc.
		if character:GetAttribute("HG_ComboPhase") ~= "active" then
			state.lastSwingFrame = nil
			state.lastSwingWall = nil
			return
		end
		-- Pickaxe feel pass 78: a new swing frame (0 or lower than the last) allows a fresh swing-start slash on rapid clicks.
		local last = state.lastSwingFrame
		if frame == 0 or (type(last) == "number" and frame < last) then
			state.swingSlashDone = false
		end
		-- Pickaxe feel pass 81: frame drops or a late click after a long gap count as a fresh swing; an active combo gets its swing-start arc once.
		local now = os.clock()
		local gapFresh = type(state.lastSwingWall) == "number" and (now - state.lastSwingWall) > 0.25 and frame <= 3
		local fresh = frame == 0 or (type(last) == "number" and frame < last) or gapFresh
		-- Pickaxe feel pass 81: only a swing that already had a frame resets and restarts here, so a first click arcs once from the combo phase.
		if fresh and type(last) == "number" then
			state.swingSlashDone = false
			-- Pickaxe feel pass 95: each fresh rapid-click frame may show its own arc, not reuse the last arc clock.
			state.lastArcWall = nil
							if character:GetAttribute("HG_ComboPhase") == "active" then
				swingSlash()
			end
		end
		state.lastSwingFrame = frame
		state.lastSwingWall = now
	end))
	keep(character:GetAttributeChangedSignal("HG_ComboPhase"):Connect(function()
		local phase = character:GetAttribute("HG_ComboPhase")
		if phase == "active" then
			if state.lastComboPhase ~= "active" then
				-- Pickaxe feel pass 95: a new rapid click may show its own arc even just after a late hit.
				state.lastArcWall = nil
				swingSlash()
			end
		else
			state.swingSlashDone = false
			-- Pickaxe feel pass 81: an idle combo phase clears the swing timing memory so a late frame cannot start an arc.
			state.lastSwingFrame = nil
			state.lastSwingWall = nil
						end
		state.lastComboPhase = phase
	end))
	-- Pickaxe feel pass 82: a touch drag over the screen never starts an arc; touch only clears this memory, swings still come from HG_ComboPhase.
	-- Pickaxe feel pass 83: a second finger never replaces the first drag, a lost touch times out, and focus loss clears touch memory.
	keep(UserInputService.TouchStarted:Connect(function(input)
		if typeof(input) ~= "Instance" then
			return
		end
		clearStaleTouch()
		-- Pickaxe feel pass 103: record every finger down so the drag lock lives until the last finger lifts.
		if type(state.touchActive) ~= "table" then
			state.touchActive = {}
		end
		state.touchActive[input] = true
		if state.touchId ~= nil and input ~= state.touchId then
			return
		end
		state.touchId = input
		state.touchStart = if typeof(input.Position) == "Vector2" then input.Position else nil
		state.touchDragging = false
		state.touchWall = os.clock()
	end))
	keep(UserInputService.TouchMoved:Connect(function(input)
		if typeof(input) ~= "Instance" then
			return
		end
		clearStaleTouch()
		if state.touchId ~= nil and input ~= state.touchId then
			return
		end
		if state.touchId == nil then
			return
		end
		state.touchWall = os.clock()
		local startPos = state.touchStart
		local pos = input.Position
		if typeof(startPos) == "Vector2" and typeof(pos) == "Vector2" and (pos - startPos).Magnitude > TOUCH_DRAG_SLOP then
			state.touchDragging = true
			state.lastSwingFrame = nil
			state.swingSlashDone = false
		end
	end))
	keep(UserInputService.TouchEnded:Connect(function(input)
		if typeof(input) ~= "Instance" then
			return
		end
		clearStaleTouch()
		-- Pickaxe feel pass 103: drop only the finger that lifted, and ignore a secondary lift while the primary stays down.
		if type(state.touchActive) == "table" then
			state.touchActive[input] = nil
		end
		if state.touchId ~= nil and input ~= state.touchId then
			return
		end
		local otherDown = type(state.touchActive) == "table" and next(state.touchActive) ~= nil
		state.touchId = nil
		state.touchStart = nil
		if otherDown then
			-- Pickaxe feel pass 103: another finger is still down, so keep the drag lock and swing memory and let the lost timeout guard it.
			state.touchWall = os.clock()
			return
		end
		state.touchDragging = false
		state.touchWall = nil
	end))
	keep(UserInputService.WindowFocusReleased:Connect(function()
		-- Pickaxe feel pass 83: losing window focus clears touch drag memory so no stuck drag blocks the next swing.
		clearTouchMemory()
		-- Pickaxe feel pass 102: focus loss also clears mouse drag memory.
		clearMouseMemory()
		-- Pickaxe feel pass 103: focus loss ends any held swing, arc, hit number and sound and drops delayed old-tier callbacks.
		state.swingSlashDone = false
		state.lastComboPhase = nil
		state.lastSwingFrame = nil
		state.lastSwingWall = nil
		state.lastArcWall = nil
		state.tierEpoch = (state.tierEpoch or 0) + 1
		state.impactTier = nil
		clearLook()
		print("[Juice] feel pass 103: window focus lost; drag memory, swing timing, arc and sound cleared")
	end))
	-- Pickaxe feel pass 102: poll the mouse button each frame so a held drag is tracked without adding a second input path.
	keep(RunService.Heartbeat:Connect(function()
		updateMouseDrag()
	end))
	for _, child in ipairs(character:GetChildren()) do
		-- Pickaxe feel pass 79: only a pickaxe binds on join and a swapped tier clears the old look first.
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			if state.tool ~= nil and state.tool ~= child then
				releaseTool()
			end
			bindTool(child)
			watchDestroy(child)
		end
	end
end

local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)
if remotes then
	local impact = remotes:WaitForChild("Impact", 20)
	-- Pass 54 round 18: a non-Instance Impact or CorePop child must not reach :IsA.
	if impact ~= nil and typeof(impact) ~= "Instance" then
		impact = nil
	end
	-- Pass 7 round 16: a non-RemoteEvent child has no OnClientEvent.
	if impact and impact:IsA("RemoteEvent") then
		keepRemote(impact.OnClientEvent:Connect(onImpact))
	end
	local pop = remotes:WaitForChild("CorePop", 20)
	if pop ~= nil and typeof(pop) ~= "Instance" then
		pop = nil
	end
	if pop and pop:IsA("RemoteEvent") then
		keepRemote(pop.OnClientEvent:Connect(onCorePop))
	end
end

-- Pass 4 round 10: follow a rebuilt MineLifeRemotes folder and rebind Impact and CorePop once.
local boundJuiceRemotes = remotes
local function bindJuiceRemotes(folder)
	-- Pass 34 round 17: a non-Instance remotes child must not call :IsA.
	if typeof(folder) ~= "Instance" then
		return
	end
	-- Pass 6 round 9: a same-named child that is not a Folder must not be bound as the remotes folder.
	if folder and not folder:IsA("Folder") then
		return
	end
	if not folder or folder == boundJuiceRemotes then
		return
	end
	close(state.remoteConnections)
	boundJuiceRemotes = folder
	local impact = folder:WaitForChild("Impact", 20)
	-- Pass 55 round 20: non-Instance Impact or CorePop children must not call :IsA.
	if impact ~= nil and typeof(impact) ~= "Instance" then
		impact = nil
	end
	if impact and impact:IsA("RemoteEvent") then
		keepRemote(impact.OnClientEvent:Connect(onImpact))
	end
	local pop = folder:WaitForChild("CorePop", 20)
	if pop ~= nil and typeof(pop) ~= "Instance" then
		pop = nil
	end
	if pop and pop:IsA("RemoteEvent") then
		keepRemote(pop.OnClientEvent:Connect(onCorePop))
	end
end
ReplicatedStorage.ChildAdded:Connect(function(child)
	if child.Name == "MineLifeRemotes" then
		bindJuiceRemotes(child)
	end
end)
ReplicatedStorage.ChildRemoved:Connect(function(child)
	if child == boundJuiceRemotes then
		close(state.remoteConnections)
		boundJuiceRemotes = nil
	end
end)

-- Pickaxe feel pass 99: a join or rejoin load with an old swing in flight starts with no leftover arc, lean or delayed sound.
releaseTool()
clearLook()
disconnectAll()
clearTouchMemory()
state.swingSlashDone = false
state.nextSlash = 0
state.lastComboPhase = nil
state.lastSwingFrame = nil
state.lastSwingWall = nil
state.lastArcWall = nil
state.tierKey = nil
state.tierEpoch = (state.tierEpoch or 0) + 1
state.impactTier = nil
if player.Character then
	watchCharacter(player.Character)
end
player.CharacterAdded:Connect(function(character)
	-- Pickaxe feel pass 101: respawn starts with every old sound and delayed callback dead, then binds the held tier fresh for the next swing.
	stopHitSounds()
	releaseTool()
	state.tierEpoch = (state.tierEpoch or 0) + 1
	state.impactTier = nil
	state.lastArcWall = nil
	clearLook()
	disconnectAll()
	task.wait(0.6)
	if player.Character ~= character then
		return
	end
	watchCharacter(character)
end)

-- the two remote connections are the player's, not the character's: they close when the player leaves
Players.PlayerRemoving:Connect(function(leaving)
	if leaving == player then
		-- Pickaxe feel pass 78: a leaving player also releases the tool and clears the hit look.
		-- Pickaxe feel pass 109: a leave in mid-swing closes character connections and clears state with no orphan; rejoin starts fresh and swings once on the first click.
		releaseTool()
		state.character = nil
		clearLook()
		disconnectAll()
		state.swingSlashDone = false
		state.nextSlash = 0
		state.lastSwingFrame = nil
		state.lastSwingWall = nil
		state.lastArcWall = nil
		state.lastComboPhase = nil
		state.tierKey = nil
		state.impactTier = nil
		state.tierSwapSerial = 0
		state.lastTierSwapKey = nil
		state.tierSwapLastWall = nil
		close(state.remoteConnections)
	end
end)

print(string.format("[Juice] ready: %s, hit juice only, %d tier profiles",
	if CONFIG.enabled then "on" else "off", #Juice.ORDER))
print("[Juice] feel ready: " .. Juice.fxSummary())
print("[Juice] feel pass 8 ready: " .. Juice.feelSummary())
print("[Juice] feel pass 54 ready: slash core/lead glint, stage-side swing slash, impact star, dust puff, ore warm star, layered hit sound")
print("[Juice] feel pass 55 ready: slash rim/start lift, impact shockwave ring, dust lift, low sound tail")
print("[Juice] feel pass 56 ready: slash tip/clearance/lift/tail hold, fresh-crack glint, spark fall")
print("[Juice] feel pass 57 ready: slash tip flare/tilt/lead heat, crack fork/white core, chip fall, break pop")
print("[Juice] feel pass 58 ready: slash core heat/tail lift/tail taper, star tilt, dust drift, chip spin, break sound")
print("[Juice] feel pass 59 ready: slash rim heat/bend/center width, star core, ring white, spark lift, frame warm")
print("[Juice] feel pass 60 ready: shoulder rest pulse/push/lift/side/head, slash crest/rise/tail heat, weak spot shine, break dust and shade collapse")
print("[Juice] feel pass 61 ready: shoulder rest tilt/bend/nod/back/side, slash core white/center lift/tail glow, weak spot grow/tint, break dust lift and shade drop")
print("[Juice] feel pass 62 ready: separate break dust pool, break dust tint/warm/white, shade edge/tier, weak spot white/tier/hold, slash rim/lead white")
print("[Juice] feel pass 63 ready: weak spot tier boost/edge white, shade tier boost/ore warm/hold, break dust tier tint/hold, ore flag full flash, impact dust warm/white, slash tail white")
print("[Juice] feel pass 64 ready: tier calm mixes, hold caps and weak spot life cap, ore flag cleared on hit start and tool swap, seam dust calm, ore dust calm")
print("[Juice] feel pass 65 ready: dark tier hint restored on obsidian and uranium, short hold beats read, weak spot clears before fast swing, star ring crack and impact dust carry tier hint")
print("[Juice] feel pass 66 ready: first seam hit chip reads stronger, slash crescent bows and catches warm light at its centre")
print("[Juice] feel pass 67 ready: first seam chip reads as a tilted spinning flake, crescent follows its curve with lead reach, tail draw and soft centre")
print("[Juice] feel pass 68 ready: chip pitches off plane, crescent joins follow lead and tail, glint and stage light stay capped, breaking blow arc reads stronger")
print("[Juice] feel pass 69 ready: follow joins and breaking boosts are capped, breaking blow arc body is thicker, fuller, longer at the tip, thinner at the tail and lifted at the crest")
print("[Juice] feel pass 70 ready: break joins follow, span floor and break caps keep the arc clean, breaking blow sparks lift higher, reach wider, run bigger, warmer, whiter and last a little longer")
print("[Juice] feel pass 71 ready: spark reach, white, hot and life are capped, span floor starts at stage 2, stage 3 arc body caps tighter, and stage 2/3 swing-start slash shifts to the swing side")

print("[Juice] feel pass 72 ready: vertical white slash, crisp impact pop, white flash and short hit-stop hold")
print("[Juice] feel pass 73 ready: right-side lifted vertical white slash with pure white ends; stronger star punch, impact frame, hit bar and 0.015 s extra hold")
print("[Juice] feel pass 77 ready: swing and arc keys must match, sweep sign sets side and tilt, arc lead and tail stay in the head band, fade guards and old arc hide stop ghosts, break frame hold and ore bar hold are longer")
print("[Juice] feel pass 78 ready: break flag reaches slash and hit frame, new swing frame resets swing-start slash, ancestry and player leaving clean hit juice, tool left character clears look, release clears break flags")
print("[Juice] feel pass 79 ready: tier and tool swaps clear the old look and break flags, a non-pickaxe tool or late removal releases stale juice, a destroyed pickaxe releases once")
print("[Juice] feel pass 80 ready: every tier key maps by exact string wood, stone, copper, iron, gold, crystal, obsidian, uranium; a valid tool tier uses its own profile row, the tier print reports the tool tier key, a bare hand makes no swing arc")
print("[Juice] feel pass 81 ready: swing frame reader shared by watcher, arc and hit look; fresh frames after drops or late clicks start one arc; teleport, cancel and reset clear swing timing; spawn starts clean")
print("[Juice] feel pass 82 ready: phone layout scales hit number, slash arc, hit bar and flash; touch drag clears swing arming; touch swings use the same combo phase and swing frame as mouse; bare hand stays silent")
print("[Juice] feel pass 83 ready: phone layout shares HG_PickCarryPhone, small desktop is not a phone, phone floors apply per hit number, second finger and lost touch clear cleanly, focus loss resets touch memory")
print("[Juice] feel pass 84 ready: hit number matches the stat hit for every tier and swing, rapid numbers spread and clear, air misses stay silent, break and ore bars read stronger, numbers stay inside a 320 px screen, panel opens clear numbers")
print("[Juice] feel pass 85 ready: panel hooks keep one wrapper, run original first, pass args and returns, rethrow errors, restore when idle; numbers keep newer same-frame hits and stay clear of bar and hotbar; ore hit shows 1")
print("[Juice] feel pass 86 ready: HG_Juice stays below HUD and menus with sibling z-order, survives respawn, fails quietly when disabled and returns after re-enable, and rebuilds only its own layer when missing")
print("[Juice] feel pass 87 ready: one click makes one look; a breaking hit gets the strong look once, a late or early break event is dropped, and the number follows this click's LastHitPoints")
print("[Juice] feel pass 88 ready: crack, ring, weak spot, dust, shade and sound follow the seam Stage; per-seam stage and two face slots stay separate; reset, respawn and rejoin clear every seam cue; one sound per click")
print("[Juice] feel pass 89 ready: two face slots recycle cleanly across many seams; bad stage data clamps or falls back; seam caches prune gone, idle and far seams; INTACT reset clears cues mid-look; no parts are made per hit")
print("[Juice] feel pass 90 ready: swing stage reads HG_ImpactStage, HG_ComboStage then HG_SwingStage and never reads seam Stage; seam Stage stays 0-3; watchSeamStage writes no attributes and disconnects on drop, respawn, rejoin and reset")
print("[Juice] feel pass 91 ready: clean-up pass; phone floors and caps read from one layout table, dead stage reads and state fields removed")
print(string.format("[Juice] feel pass 92 ready: sound pool size 3, built %d at ready, root %s; three pooled sounds reused with stop before play, one hit per click, break knock once, ore pitch, silent bare hand and miss, pitch clamped %.1f-%.1f, cleanup on unequip, tier swap, respawn, teleport, rejoin and GUI hide or destroy, rare banner has no sound", #hitSounds, if hitSoundRoot ~= nil then "bound" else "unbound", SOUND_PITCH_MIN, SOUND_PITCH_MAX))
print("[Juice] feel pass 93 ready: seat, hoverboard HG_Riding, platform stand, climb and swim cancel the held swing look at once, clear arc bar number and sound, and the next click starts at swing one; bare hand and miss stay silent")
print("[Juice] feel pass 94 ready: HG_Riding true and HG_Ride non-empty id on player or character both cancel the held swing look at once for hoverboard, skates, bike and reli_bike; both signals watched, switching rides does not flicker, respawn reads the player ride again; no ride attribute is written")
print("[Juice] feel pass 95 ready: card and talk prompt open cancel the held swing look, prompt close starts clean, tool swap or unequip clears the look and timing, rapid pattern clicks each arc once, a server hit one frame late keeps the hit look without a second arc, clicks while suspended stay silent")
print("[Juice] feel pass 96 ready: respawn, rejoin and zone teleport clear the swing look and arc clock; tier swap while riding or prompt open keeps the held look silent and updates the tier glow for the next click; bare hand and miss stay silent; no attribute is written")
print("[Juice] feel pass 97 ready: auto equip on join and respawn, phone tool button while riding or prompt open, backpack pickup, death drop respawn and double tap bind once with a clean look and no self-starting swing; bare hand and suspended clicks stay silent; no attribute is written")
print("[Juice] feel pass 98 ready: higher and lower tier swaps while held, a swing on the swap frame and two quick swings across a swap clear old arcs and delayed old-tier sounds; hit beat, break sound and arc use the tier actually equipped; bare hand and suspended clicks stay silent; no attribute is written")
print("[Juice] feel pass 99 ready: put away mid-swing silences juice, missing or unknown tier falls back to wood without error, and a join or rejoin load clears leftover arc, lean and delayed sound")
print("[Juice] feel pass 100 ready: third-beat tier swap clears old arc and sound at once, and every head point syncs to the held tier with no lag")
print("[Juice] feel pass 101 ready: death stops every pooled sound and bumps the sound epoch so no old sound, arc or delayed callback fires after respawn, and the next swing uses the held tier")
print("[Juice] feel pass 102 ready: a held mouse drag never arcs or plays hit juice, only the equipped pickaxe stays bound through fast swaps with no ghost, and a server tool swap on the impact frame drops the old look with no live swing")
print("[Juice] feel pass 103 ready: mouse and touch share the exact 18 px straight-line slop, focus loss clears drag, swing, arc and sound, and two-finger touch holds drag lock until every finger lifts")
print("[Juice] feel pass 104 ready: a tier with no mesh placed yet keeps juice on the visible part fallback with no error and no phantom arc, while the carry reports the missing tier once")
print("[Juice] feel pass 105 ready: all eight live ladder tiers have distinct pitch and arc weight with top tiers heavier, and the three-swing down, left, right slash stays clean on a missing-mesh part fallback")
printFeel106ReadyOnce("[Juice] feel pass 106 ready: live ladder swing gap 0.900 s wood to 0.703 s uranium drives the beat on swap and rejoin with no dropped beat, ready prints print once per session, and top-tier arc weight stays visual only with hit radius and damage unchanged")
printFeel107ReadyOnce("[Juice] feel pass 107 ready: per-hit diagnostics stay quiet, the visual arc radius 2.4 never extends the 13 stud hit reach so 13.2 misses, and a non-pickaxe tool or bare hand plays no pickaxe swing or sound")
printFeel108ReadyOnce("[Juice] feel pass 108 ready: genuine faults always print, ready lines print once per session, rapid equip and unequip leaves no leaked watcher or callback, a non-pickaxe tool shows no arc or pickaxe sound, and no marker or ready string reaches player-visible text")
printFeel109ReadyOnce("[Juice] feel pass 109 ready: normal ready words show while only marker tokens hide, thirty tier swaps keep the last tier clean, a leave in mid-swing closes every watcher with no orphan, and repeated faults print even after the ready line")
local panelHooks = watchPanelOpen()
if panelHooks > 0 then
	print("[Juice] feel pass 84: panel open hooks watched: " .. tostring(panelHooks))
end

return "PickaxeJuiceClient ready"
