import pathlib, shutil
root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
j = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'
t = j.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

rep('''local PHONE_LAYOUT = {
\tnumberMin = 32,
\tarcRadiusMin = 1.8,
\tarcThicknessMin = 0.20,
\tflashTransparencyMin = 0.62,
\ttintBrightnessMax = 0.04,
\ttintContrastMax = 0.20,
\tbarWidthMax = 0.62,
\tbarHeightMin = 0.012,
}
''', '''local PHONE_LAYOUT = {
\tnumberMin = 32,
\tarcRadiusMin = 1.8,
\tarcThicknessMin = 0.20,
\tflashTransparencyMin = 0.62,
\ttintBrightnessMax = 0.04,
\ttintContrastMax = 0.20,
\tbarWidthMax = 0.62,
\tbarHeightMin = 0.012,
}
-- Pickaxe feel pass 84: hit number accuracy, spread and cleanup; break bar and ore bar strength; screen-safe placement.
local FEEL_PASS_84 = 84
local NUMBER_SCREEN_MARGIN = 24
local NUMBER_SPREAD = {
\tVector3.new(0, 0, 0),
\tVector3.new(0.55, 0.14, 0),
\tVector3.new(-0.55, 0.14, 0),
\tVector3.new(0, 0.38, 0.48),
\tVector3.new(0, 0.38, -0.48),
\tVector3.new(0.36, 0.60, 0),
}
local BREAK_BAR_WIDTH_GAIN = 1.12
local ORE_BAR_WIDTH_GAIN = 1.06
local BREAK_FLASH_ALPHA_GAIN = 0.06
''')
rep('''\tbarTween = nil,
\tframeTween = nil,
}
''', '''\tbarTween = nil,
\tframeTween = nil,
\t-- Pickaxe feel pass 84: hit number spread counter so rapid numbers fan out instead of stacking on one point.
\tnumberSerial = 0,
}
''')
rep('''local clearBanner = function() end
local stopHitSounds = function() end
''', '''local clearBanner = function() end
local stopHitSounds = function() end

-- Pickaxe feel pass 84: clear every pooled hit number at once and reset the spread so no stale number stays on screen.
local function clearNumberPool()
\tlocal p = hitPool
\tif type(p) ~= "table" or type(p.numbers) ~= "table" then
\t\tstate.numberSerial = 0
\t\treturn 0
\tend
\tlocal cleared = 0
\tfor _, slot in ipairs(p.numbers) do
\t\tif type(slot) == "table" then
\t\t\tif slot.tween then
\t\t\t\tslot.tween:Cancel()
\t\t\t\tslot.tween = nil
\t\t\tend
\t\t\tif slot.labelTween then
\t\t\t\tslot.labelTween:Cancel()
\t\t\t\tslot.labelTween = nil
\t\t\tend
\t\t\tslot.token = (if type(slot.token) == "number" then slot.token else 0) + 1
\t\t\tif slot.part and slot.part.Parent then
\t\t\t\tslot.part.CFrame = PARK
\t\t\tend
\t\t\tif slot.label and slot.label.Parent then
\t\t\t\tslot.label.TextTransparency = 1
\t\t\t\tslot.label.TextStrokeTransparency = 1
\t\t\tend
\t\t\tif slot.billboard and slot.billboard.Parent then
\t\t\t\tslot.billboard.Enabled = false
\t\t\tend
\t\t\tcleared += 1
\t\tend
\tend
\tstate.numberSerial = 0
\treturn cleared
end

-- Pickaxe feel pass 84: wrap the HUD panel open hooks when present so opening a panel mid-number clears the numbers at once.
local function watchPanelOpen()
\tif type(_G) ~= "table" then
\t\treturn 0
\tend
\tlocal wrapped = 0
\tfor _, name in ipairs({ "HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile" }) do
\t\tlocal fn = _G[name]
\t\tif type(fn) == "function" and fn ~= clearNumberPool then
\t\t\tlocal original = fn
\t\t\t_G[name] = function(...)
\t\t\t\tclearNumberPool()
\t\t\t\treturn original(...)
\t\t\tend
\t\t\twrapped += 1
\t\tend
\tend
\treturn wrapped
end
''')
rep('''\tclearBanner()
\tstopHitSounds()
\t-- Pass 50 round 03: a non-table CONFIG must not be written by the look reset.
''', '''\tclearBanner()
\tstopHitSounds()
\t-- Pickaxe feel pass 84: clear hit numbers and their labels before the rest of the look reset so no stale number stays on screen.
\tclearNumberPool()
\t-- Pass 50 round 03: a non-table CONFIG must not be written by the look reset.
''')
rep('''\t\t\tif slot.billboard then
\t\t\t\t-- Pass 10 round 12: a destroyed pooled billboard must not be written on death or respawn.
\t\t\t\tif slot.billboard.Parent then
\t\t\t\t\tslot.billboard.Enabled = false
\t\t\t\tend
\t\t\tend
\t\tend
''', '''\t\t\tif slot.label and slot.label.Parent then
\t\t\t\t-- Pickaxe feel pass 84: a cleared number label is hidden too, not only its host.
\t\t\t\tslot.label.TextTransparency = 1
\t\t\t\tslot.label.TextStrokeTransparency = 1
\t\t\tend
\t\t\tif slot.billboard then
\t\t\t\t-- Pass 10 round 12: a destroyed pooled billboard must not be written on death or respawn.
\t\t\t\tif slot.billboard.Parent then
\t\t\t\t\tslot.billboard.Enabled = false
\t\t\t\tend
\t\t\tend
\t\tend
''')
# hit points helper before floatNumber
rep('''local function floatNumber(at: Vector3, points: number, critical: boolean)
''', '''-- Pickaxe feel pass 84: replay the server progression from the pre-hit MineStr so the number matches the stat hit even when the old LastHitPoints is still replicated.
local function hitNumberPoints(pick, hitsBefore, dealt): number
\tlocal p = tonumber(pick) or 1
\tif p ~= p or math.abs(p) == math.huge then
\t\tp = 1
\tend
\tp = math.clamp(math.floor(p), 1, 8)
\tlocal h = tonumber(hitsBefore)
\tif h == nil or h ~= h or math.abs(h) == math.huge or h < 0 then
\t\th = nil
\telse
\t\th = math.floor(h)
\tend
\tif h == nil then
\t\tlocal d = tonumber(dealt)
\t\tif d ~= nil and d == d and d > 0 and math.abs(d) ~= math.huge then
\t\t\treturn math.clamp(math.floor(d), 1, 2)
\t\tend
\t\treturn 1
\tend
\tlocal points = 1
\tif p >= 3 then
\t\tpoints = 2
\tend
\tlocal progression = 1 + math.floor((math.clamp(p, 1, 8) - 1) / 2)
\th += progression
\tif p >= 2 and h % 3 == 0 then
\t\th += 1
\t\tpoints = 2
\tend
\tif p >= 2 and h % 2 == 0 then
\t\th += 1
\t\tpoints = 2
\tend
\treturn points
end

-- Pickaxe feel pass 84: keep the hit number inside the viewport at 320 px width and spread rapid hits around the hit point.
local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3
\tlocal index = (math.max(1, math.floor(tonumber(serial) or 1)) - 1) % #NUMBER_SPREAD + 1
\tlocal spread = NUMBER_SPREAD[index]
\tlocal origin = at + spread
\tlocal camera = workspace.CurrentCamera
\tif typeof(camera) ~= "Instance" or not camera:IsA("Camera") then
\t\treturn origin
\tend
\tlocal ok, point = pcall(function()
\t\treturn camera:WorldToViewportPoint(origin)
\tend)
\tif not ok or typeof(point) ~= "Vector3" or point.X ~= point.X or point.Y ~= point.Y or point.Z ~= point.Z or point.Z <= 0 then
\t\treturn origin
\tend
\tlocal size = camera.ViewportSize
\tlocal width = tonumber(size and size.X) or 0
\tlocal height = tonumber(size and size.Y) or 0
\tif width <= 0 or height <= 0 then
\t\treturn origin
\tend
\tlocal margin = if onPhone then NUMBER_SCREEN_MARGIN else NUMBER_SCREEN_MARGIN / 2
\tlocal maxX = math.max(margin, width - margin)
\tlocal maxY = math.max(margin, height - margin)
\tlocal x = math.clamp(point.X, margin, maxX)
\tlocal y = math.clamp(point.Y, margin, maxY)
\tif x == point.X and y == point.Y then
\t\treturn origin
\tend
\tlocal rayOk, ray = pcall(function()
\t\treturn camera:ViewportPointToRay(x, y)
\tend)
\tif rayOk and ray ~= nil and typeof(ray.Origin) == "Vector3" and typeof(ray.Direction) == "Vector3" then
\t\treturn ray.Origin + ray.Direction * point.Z
\tend
\treturn origin
end

local function floatNumber(at: Vector3, points: number, critical: boolean)
''')
rep('''\thost.CFrame = CFrame.new(at)
\tslot.billboard.Enabled = true
''', '''\t-- Pickaxe feel pass 84: fan rapid hit numbers apart and keep them inside the screen edge.
\tstate.numberSerial = (if type(state.numberSerial) == "number" and state.numberSerial == state.numberSerial then state.numberSerial else 0) + 1
\tlocal numberAt = numberOrigin(at, state.numberSerial, phoneNow())
\thost.CFrame = CFrame.new(numberAt)
\tslot.billboard.Enabled = true
''')
# frame break transparency and bar gains
rep('''\tif onPhone then
\t\timpactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, 0.62)
''', '''\t-- Pickaxe feel pass 84: a breaking blow flashes a touch stronger than a plain hit; the phone cap below still keeps it readable.
\tif state.impactBreaking == true then
\t\timpactFrame.BackgroundTransparency = math.max(0.02, impactFrame.BackgroundTransparency - BREAK_FLASH_ALPHA_GAIN)
\tend
\tif onPhone then
\t\timpactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, 0.62)
''')
rep('''\t\tbarWidth = barWidth * (1 + impactBarPop)
\t\tbarHeight = barHeight * (1 + impactBarPop)
\t\t-- Pickaxe feel pass 82: on a phone the hit bar stays capped to the middle of the screen and thick enough to read.
''', '''\t\tbarWidth = barWidth * (1 + impactBarPop)
\t\tbarHeight = barHeight * (1 + impactBarPop)
\t\t-- Pickaxe feel pass 84: a break hit reads stronger and an ore hit bar runs a touch longer than a seam; the phone cap below still holds.
\t\tif state.impactBreaking == true then
\t\t\tbarWidth = barWidth * BREAK_BAR_WIDTH_GAIN
\t\t\tbarHeight = barHeight * BREAK_BAR_WIDTH_GAIN
\t\tend
\t\tif state.impactOreHit == true then
\t\t\tbarWidth = barWidth * ORE_BAR_WIDTH_GAIN
\t\tend
\t\t-- Pickaxe feel pass 82: on a phone the hit bar stays capped to the middle of the screen and thick enough to read.
''')
# air miss guard and number computation
rep('''\tlocal oreHit = _tier == "ore"
\t-- Pickaxe feel pass 63 round 07: the ore flag is set before every cue and cleared at the end so it covers the whole break flash.
\tstate.impactOreHit = oreHit
''', '''\tlocal oreHit = _tier == "ore"
\t-- Pickaxe feel pass 84: a plain miss on air gives no hit bar, no flash and no number.
\tlocal hitSeam = seamNear(at)
\tif hitSeam ~= nil and typeof(hitSeam) ~= "Instance" then
\t\thitSeam = nil
\tend
\tif hitSeam == nil and not oreHit then
\t\treturn
\tend
\tlocal hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")
\t-- Pickaxe feel pass 63 round 07: the ore flag is set before every cue and cleared at the end so it covers the whole break flash.
\tstate.impactOreHit = oreHit
''')
rep('''\t\tlocal hits = seam and seam:GetAttribute("MineStr")
\t\t-- Pass 5 round 17: the equipped pickaxe Tier is the authority for the hit number too.
\t\tlocal points = Juice.hitPoints(pickNow(), hits)
\t\tlocal dealt = seam and seam:GetAttribute("LastHitPoints")
\t\tif type(dealt) == "number" and dealt > 0 then
\t\t\tpoints = math.clamp(math.floor(dealt), 1, 2)
\t\tend
\t\tfloatNumber(at, points, points >= 2)
''', '''\t\tlocal hits = seam and seam:GetAttribute("MineStr")
\t\t-- Pass 5 round 17: the equipped pickaxe Tier is the authority for the hit number too.
\t\tlocal points = Juice.hitPoints(pickNow(), hits)
\t\tlocal dealt = seam and seam:GetAttribute("LastHitPoints")
\t\tif type(dealt) == "number" and dealt > 0 then
\t\t\tpoints = math.clamp(math.floor(dealt), 1, 2)
\t\tend
\t\t-- Pickaxe feel pass 84: the server fires Impact before it writes the new MineStr and LastHitPoints, so a stale old value must not win over the exact stat rule.
\t\tpoints = hitNumberPoints(pickNow(), hitsBefore, dealt)
\t\tfloatNumber(at, points, points >= 2)
''')
# add watchPanelOpen near end and ready print
rep('''print("[Juice] feel pass 83 ready: phone layout shares HG_PickCarryPhone, small desktop is not a phone, phone floors apply per hit number, second finger and lost touch clear cleanly, focus loss resets touch memory")
''', '''print("[Juice] feel pass 83 ready: phone layout shares HG_PickCarryPhone, small desktop is not a phone, phone floors apply per hit number, second finger and lost touch clear cleanly, focus loss resets touch memory")
print("[Juice] feel pass 84 ready: hit number matches the stat hit for every tier and swing, rapid numbers spread and clear, air misses stay silent, break and ore bars read stronger, numbers stay inside a 320 px screen, panel opens clear numbers")
local panelHooks = watchPanelOpen()
if panelHooks > 0 then
\tprint("[Juice] feel pass 84: panel open hooks watched: " .. tostring(panelHooks))
end
''')
j.write_text(t)
shutil.copyfile(j, root / 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')
print('patched pass 84')
