import pathlib, shutil
root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
j = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'
t = j.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

rep('''local BREAK_BAR_WIDTH_GAIN = 1.12
local ORE_BAR_WIDTH_GAIN = 1.06
local BREAK_FLASH_ALPHA_GAIN = 0.06
''', '''local BREAK_BAR_WIDTH_GAIN = 1.12
local ORE_BAR_WIDTH_GAIN = 1.06
local BREAK_FLASH_ALPHA_GAIN = 0.06
-- Pickaxe feel pass 85: panel wrapper table, screen safe zones for numbers, and a single wrapper per HUD hook.
local PANEL_OPEN_HOOKS = { "HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile" }
local NUMBER_TOP_CLEARANCE = 52
local NUMBER_BAR_CLEARANCE = 26
local NUMBER_HOTBAR_CLEARANCE = 96
local panelHookRecords = {}
''')
rep('''local function clearNumberPool()
\tlocal pool = hitPool
\tif type(pool) ~= "table" or type(pool.numbers) ~= "table" then
\t\tstate.numberSerial = 0
\t\treturn 0
\tend
\tlocal cleared = 0
\tfor _, slot in ipairs(pool.numbers) do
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
''', '''local function clearNumberPool(beforeSerial: number?): number
\tlocal pool = hitPool
\tif type(pool) ~= "table" or type(pool.numbers) ~= "table" then
\t\tstate.numberSerial = 0
\t\treturn 0
\tend
\tlocal cutoff = tonumber(beforeSerial)
\tif cutoff ~= nil and (cutoff ~= cutoff or math.abs(cutoff) == math.huge) then
\t\tcutoff = nil
\tend
\tlocal cleared = 0
\tlocal kept = 0
\tfor _, slot in ipairs(pool.numbers) do
\t\tif type(slot) == "table" then
\t\t\t-- Pickaxe feel pass 85: a number from a newer hit played while a panel hook ran is kept, not parked or hidden.
\t\t\tif cutoff ~= nil and type(slot.serial) == "number" and slot.serial > cutoff then
\t\t\t\tkept += 1
\t\t\telse
\t\t\t\t-- Pickaxe feel pass 85: bump the token before cancelling so a cancelled tween or late timer can never bring the label back.
\t\t\t\tslot.token = (if type(slot.token) == "number" then slot.token else 0) + 1
\t\t\t\tif slot.tween then
\t\t\t\t\tslot.tween:Cancel()
\t\t\t\t\tslot.tween = nil
\t\t\t\tend
\t\t\t\tif slot.labelTween then
\t\t\t\t\tslot.labelTween:Cancel()
\t\t\t\t\tslot.labelTween = nil
\t\t\t\tend
\t\t\t\tif slot.part and slot.part.Parent then
\t\t\t\t\tslot.part.CFrame = PARK
\t\t\t\tend
\t\t\t\tif slot.label and slot.label.Parent then
\t\t\t\t\tslot.label.Text = ""
\t\t\t\t\tslot.label.TextTransparency = 1
\t\t\t\t\tslot.label.TextStrokeTransparency = 1
\t\t\t\tend
\t\t\t\tif slot.billboard and slot.billboard.Parent then
\t\t\t\t\tslot.billboard.Enabled = false
\t\t\t\tend
\t\t\t\tslot.serial = nil
\t\t\t\tcleared += 1
\t\t\tend
\t\tend
\tend
\tif kept == 0 then
\t\tstate.numberSerial = 0
\tend
\treturn cleared
end

-- Pickaxe feel pass 84: wrap the HUD panel open hooks when present so opening a panel mid-number clears the numbers at once.
-- Pickaxe feel pass 85: one wrapper per hook, original kept and restored when idle, original runs first, return values and arguments pass through, an error is re-raised after no clear.
local function watchPanelOpen()
\tif type(_G) ~= "table" then
\t\treturn 0
\tend
\tif state.tool == nil then
\t\treturn 0
\tend
\tlocal wrapped = 0
\tfor _, name in ipairs(PANEL_OPEN_HOOKS) do
\t\tlocal current = _G[name]
\t\tlocal record = panelHookRecords[name]
\t\tif record ~= nil and current == record.wrapper then
\t\t\t-- already wrapped: never stack a second wrapper on the same hook
\t\t\tcontinue
\t\tend
\t\tif type(current) == "function" and current ~= clearNumberPool then
\t\t\tlocal original = current
\t\t\tlocal wrapper
\t\t\twrapper = function(...)
\t\t\t\t-- Idle lane leaves the original hook untouched and clears nothing.
\t\t\t\tif state.tool == nil then
\t\t\t\t\treturn original(...)
\t\t\t\tend
\t\t\t\tlocal beforeSerial = state.numberSerial
\t\t\t\tlocal result = table.pack(pcall(original, ...))
\t\t\t\tif result[1] then
\t\t\t\t\t-- Clear only after the panel hook actually succeeded, and keep numbers born during the hook.
\t\t\t\t\tclearNumberPool(beforeSerial)
\t\t\t\telse
\t\t\t\t\t-- The original hook error is passed back to its caller and no numbers are cleared on the failed open.
\t\t\t\t\terror(result[2], 0)
\t\t\t\tend
\t\t\t\treturn table.unpack(result, 2, result.n)
\t\t\tend
\t\t\tpanelHookRecords[name] = { original = original, wrapper = wrapper }
\t\t\t_G[name] = wrapper
\t\t\twrapped += 1
\t\tend
\tend
\treturn wrapped
end

local function unwrapPanelOpen(): number
\tif type(_G) ~= "table" then
\t\treturn 0
\tend
\tlocal restored = 0
\tfor _, name in ipairs(PANEL_OPEN_HOOKS) do
\t\tlocal record = panelHookRecords[name]
\t\tif record ~= nil then
\t\t\tif _G[name] == record.wrapper then
\t\t\t\t_G[name] = record.original
\t\t\tend
\t\t\tpanelHookRecords[name] = nil
\t\t\trestored += 1
\t\tend
\tend
\treturn restored
end
''')
# numberOrigin safe zones
rep('''\tlocal margin = if onPhone then NUMBER_SCREEN_MARGIN else NUMBER_SCREEN_MARGIN / 2
\tlocal maxX = math.max(margin, width - margin)
\tlocal maxY = math.max(margin, height - margin)
\tlocal x = math.clamp(point.X, margin, maxX)
\tlocal y = math.clamp(point.Y, margin, maxY)
''', '''\tlocal margin = if onPhone then NUMBER_SCREEN_MARGIN else NUMBER_SCREEN_MARGIN / 2
\tlocal maxX = math.max(margin, width - margin)
\tlocal top = math.min(margin, height / 2)
\tlocal bottom = math.max(margin, height - margin)
\tif onPhone then
\t\t-- Pickaxe feel pass 85: keep numbers below the top edge, above the hotbar and out of the centre hit bar band.
\t\ttop = math.min(NUMBER_TOP_CLEARANCE, height * 0.25)
\t\tbottom = math.max(top, height - math.min(NUMBER_HOTBAR_CLEARANCE, height * 0.28))
\tend
\tlocal maxY = math.max(top, bottom)
\tlocal x = math.clamp(point.X, margin, maxX)
\tlocal y = math.clamp(point.Y, top, maxY)
\tif onPhone then
\t\tlocal middle = height * 0.5
\t\tlocal barHalf = math.min(NUMBER_BAR_CLEARANCE, height * 0.12)
\t\tif math.abs(y - middle) < barHalf then
\t\t\ty = if y < middle then middle - barHalf else middle + barHalf
\t\t\ty = math.clamp(y, top, maxY)
\t\t\tif math.abs(y - middle) < barHalf then
\t\t\t\ty = if y < middle then math.max(top, middle - barHalf) else math.min(maxY, middle + barHalf)
\t\t\tend
\t\tend
\tend
''')
# floatNumber serial stamp: after numberSerial increment / numberAt
rep('''\tlocal numberAt = numberOrigin(at, state.numberSerial, phoneNow())
\thost.CFrame = CFrame.new(numberAt)
''', '''\tlocal numberAt = numberOrigin(at, state.numberSerial, phoneNow())
\t-- Pickaxe feel pass 85: stamp each number with its serial so a later panel clear keeps a newer hit from the same frame.
\tslot.serial = state.numberSerial
\thost.CFrame = CFrame.new(numberAt)
''')
# ore hit point after helper call
rep('''\t\tpoints = hitNumberPoints(pickNow(), hitsBefore, dealt)
\t\tfloatNumber(at, points, points >= 2)
''', '''\t\tpoints = hitNumberPoints(pickNow(), hitsBefore, dealt)
\t\t-- Pickaxe feel pass 85: an ore hit always shows 1, never a stale seam LastHitPoints.
\t\tif oreHit then
\t\t\tpoints = 1
\t\tend
\t\tfloatNumber(at, points, points >= 2)
''')
# bindTool wraps, releaseTool unwraps
rep('''\tstate.tool = tool
\tprint(string.format("[Juice] %s in hand: hit juice on", tool.Name))
''', '''\tstate.tool = tool
\t-- Pickaxe feel pass 85: equip wraps panel hooks once; repeated equip or tier swap does not stack a second wrapper.
\twatchPanelOpen()
\tprint(string.format("[Juice] %s in hand: hit juice on", tool.Name))
''')
rep('''\t-- Pickaxe feel pass 82: putting the tool away clears touch drag memory too.
\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tstate.touchWall = nil
''', '''\t-- Pickaxe feel pass 82: putting the tool away clears touch drag memory too.
\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tstate.touchWall = nil
\t-- Pickaxe feel pass 85: an idle lane restores the Boofy panel hooks to their originals so no wrapper stays installed.
\tunwrapPanelOpen()
''')
rep('''print("[Juice] feel pass 84 ready: hit number matches the stat hit for every tier and swing, rapid numbers spread and clear, air misses stay silent, break and ore bars read stronger, numbers stay inside a 320 px screen, panel opens clear numbers")
''', '''print("[Juice] feel pass 84 ready: hit number matches the stat hit for every tier and swing, rapid numbers spread and clear, air misses stay silent, break and ore bars read stronger, numbers stay inside a 320 px screen, panel opens clear numbers")
print("[Juice] feel pass 85 ready: panel hooks keep one wrapper, run original first, pass args and returns, rethrow errors, restore when idle; numbers keep newer same-frame hits and stay clear of bar and hotbar; ore hit shows 1")
''')
j.write_text(t)
shutil.copyfile(j, root / 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')
print('patched pass 85')
