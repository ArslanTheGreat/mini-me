import pathlib, shutil

root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
carry = root / 'projects/hidden-gems-beta/src/client/PickaxeCarry.luau'
juice = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'

def rep(text, old, new, n=1):
    assert text.count(old) == n, (old[:70], text.count(old))
    return text.replace(old, new)

c = carry.read_text()
c = rep(c, 'local RunService = game:GetService("RunService")\n',
 'local RunService = game:GetService("RunService")\nlocal UserInputService = game:GetService("UserInputService")\n')
c = rep(c, 'PickaxeCarry.FEEL_PASS_81 = 81\nPickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"\n',
 'PickaxeCarry.FEEL_PASS_81 = 81\nPickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"\n-- Pickaxe feel pass 82: the phone carry rests closer to the torso, and the phone flag reports the small touch viewport.\nPickaxeCarry.FEEL_PASS_82 = 82\nPickaxeCarry.PHONE_ATTR = "HG_PickCarryPhone"\nPickaxeCarry.PHONE_REST_SCALE = 0.86\nPickaxeCarry.PHONE_VIEW_MIN = 480\nPickaxeCarry.PHONE_VIEW_MAX = 900\n')
c = rep(c, 'local function clearAttributes(character, tool)\n',
 '''-- Pickaxe feel pass 82: a phone is a touch device or a small viewport; a missing camera reads as a phone only on touch.
local function phoneNow(): boolean
\tlocal touch = false
\tif UserInputService then
\t\tlocal ok, value = pcall(function()
\t\t\treturn UserInputService.TouchEnabled
\t\tend)
\t\ttouch = ok and value == true
\tend
\tlocal camera = workspace.CurrentCamera
\tif camera ~= nil and typeof(camera) ~= "Instance" then
\t\tcamera = nil
\tend
\tif camera and not camera:IsA("Camera") then
\t\tcamera = nil
\tend
\tlocal width, height = 0, 0
\tif camera then
\t\tlocal ok, size = pcall(function()
\t\t\treturn camera.ViewportSize
\t\tend)
\t\tif ok and typeof(size) == "Vector2" then
\t\t\twidth = tonumber(size.X) or 0
\t\t\theight = tonumber(size.Y) or 0
\t\tend
\tend
\tif width ~= width or height ~= height or width < 0 or height < 0 or math.abs(width) == math.huge or math.abs(height) == math.huge then
\t\twidth, height = 0, 0
\tend
\tlocal minView = tonumber(PickaxeCarry.PHONE_VIEW_MIN) or 480
\tlocal maxView = tonumber(PickaxeCarry.PHONE_VIEW_MAX) or 900
\tif not isFiniteNumber(minView) or minView <= 0 then
\t\tminView = 480
\tend
\tif not isFiniteNumber(maxView) or maxView <= 0 then
\t\tmaxView = 900
\tend
\tlocal small = width > 0 and height > 0 and (math.min(width, height) <= minView or math.max(width, height) <= maxView)
\treturn (touch and (small or width <= 0 or height <= 0)) or small
end

local function clearAttributes(character, tool)
''')
c = rep(c, '\t\t\t-- Pickaxe feel pass 80: clear the exact tier key report with the other carry flags.\n\t\t\tcharacter:SetAttribute("HG_PickCarryTier", nil)\n',
 '\t\t\t-- Pickaxe feel pass 80: clear the exact tier key report with the other carry flags.\n\t\t\tcharacter:SetAttribute("HG_PickCarryTier", nil)\n\t\t\t-- Pickaxe feel pass 82: clear the phone layout flag with the other carry flags.\n\t\t\tcharacter:SetAttribute("HG_PickCarryPhone", nil)\n')
c = rep(c, '''\tlocal okGrip, rawGrip = finiteVector3(PickaxeCarry.SHOULDER_GRIP)
\tlocal gripBase = if okGrip and rawGrip then rawGrip else Vector3.new(1.42, 0.32, -0.58)
\tlocal side = if feel and isFiniteNumber(feel.side) then math.clamp(feel.side, -0.25, 0.25) else 0
''',
 '''\tlocal okGrip, rawGrip = finiteVector3(PickaxeCarry.SHOULDER_GRIP)
\tlocal gripBase = if okGrip and rawGrip then rawGrip else Vector3.new(1.42, 0.32, -0.58)
\t-- Pickaxe feel pass 82: on a phone the carried pickaxe rests closer to the torso so it stays in frame.
\tif st.phone == true then
\t\tlocal phoneScale = tonumber(PickaxeCarry.PHONE_REST_SCALE) or 0.86
\t\tif not isFiniteNumber(phoneScale) or phoneScale <= 0 or phoneScale > 1 then
\t\t\tphoneScale = 0.86
\t\tend
\t\tgripBase = gripBase * phoneScale
\tend
\tlocal side = if feel and isFiniteNumber(feel.side) then math.clamp(feel.side, -0.25, 0.25) else 0
''')
c = rep(c, '\tlocal joint = resolve(st)\n\tif not joint then\n',
 '\t-- Pickaxe feel pass 82: read the phone layout once per step so the carry rest can sit closer on a small touch screen.\n\tst.phone = phoneNow()\n\tlocal joint = resolve(st)\n\tif not joint then\n')
c = rep(c, '\tcharacter:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))\nend\n',
 '\tcharacter:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))\n\t-- Pickaxe feel pass 82: report whether the carry is in its phone layout.\n\tcharacter:SetAttribute("HG_PickCarryPhone", st.phone == true)\nend\n')
c = rep(c, '\t\tshoulderWake = 0,\n',
 '\t\tshoulderWake = 0,\n\t\tphone = false,\n')
c = rep(c, 'print("[Carry] feel pass 81 ready: teleport and swing cancel reset the next click to swing one, idle stage reports one, fresh attach and reset clear swing timing")\n',
 'print("[Carry] feel pass 81 ready: teleport and swing cancel reset the next click to swing one, idle stage reports one, fresh attach and reset clear swing timing")\nprint("[Carry] feel pass 82 ready: phone layout flag, compact shoulder rest on small touch screens, no input listeners, same swing attributes as mouse")\n')

j = juice.read_text()
j = rep(j, 'local Lighting = game:GetService("Lighting")\n',
 'local Lighting = game:GetService("Lighting")\nlocal UserInputService = game:GetService("UserInputService")\n')
j = rep(j, 'local gui = Instance.new("ScreenGui")\n',
 '''-- Pickaxe feel pass 82: a phone is a touch device or a small viewport; a missing camera reads as a phone only on touch.
local function phoneNow(): boolean
\tlocal touch = false
\tif UserInputService then
\t\tlocal ok, value = pcall(function()
\t\t\treturn UserInputService.TouchEnabled
\t\tend)
\t\ttouch = ok and value == true
\tend
\tlocal camera = workspace.CurrentCamera
\tif camera ~= nil and typeof(camera) ~= "Instance" then
\t\tcamera = nil
\tend
\tif camera and not camera:IsA("Camera") then
\t\tcamera = nil
\tend
\tlocal width, height = 0, 0
\tif camera then
\t\tlocal ok, size = pcall(function()
\t\t\treturn camera.ViewportSize
\t\tend)
\t\tif ok and typeof(size) == "Vector2" then
\t\t\twidth = tonumber(size.X) or 0
\t\t\theight = tonumber(size.Y) or 0
\t\tend
\tend
\tif width ~= width or height ~= height or width < 0 or height < 0 or math.abs(width) == math.huge or math.abs(height) == math.huge then
\t\twidth, height = 0, 0
\tend
\tlocal small = width > 0 and height > 0 and (math.min(width, height) <= 480 or math.max(width, height) <= 900)
\treturn (touch and (small or width <= 0 or height <= 0)) or small
end

local TOUCH_DRAG_SLOP = 18

local gui = Instance.new("ScreenGui")
''')
j = rep(j, '\t\tlabel.TextSize = poolNumberSize\n',
 '\t\tlabel.TextSize = poolNumberSize\n\t\t-- Pickaxe feel pass 82: on a phone the hit number stays readable.\n\t\tif phoneNow() then\n\t\t\tlabel.TextSize = math.max(poolNumberSize, 32)\n\t\tend\n')
j = rep(j, '\tlocal slashDepth = math.max(0.01, cfgNum(CONFIG.slashDepth, 0.12))\n\tlocal span = math.rad(slashSpanDeg)\n',
 '\tlocal slashDepth = math.max(0.01, cfgNum(CONFIG.slashDepth, 0.12))\n\t-- Pickaxe feel pass 82: on a phone keep the slash arc readable with a radius and thickness floor.\n\tif phoneNow() then\n\t\tslashRadius = math.max(slashRadius, 1.8)\n\t\tslashThickness = math.max(slashThickness, 0.20)\n\tend\n\tlocal span = math.rad(slashSpanDeg)\n')
j = rep(j, '\tscale = math.clamp(scale * (1 + impactFramePop), 0.75, 1.8)\n\tstate.impactToken += 1\n',
 '\tscale = math.clamp(scale * (1 + impactFramePop), 0.75, 1.8)\n\t-- Pickaxe feel pass 82: a phone flash keeps the screen readable and the hit bar stays inside the middle of the screen.\n\tlocal onPhone = phoneNow()\n\tif onPhone then\n\t\tscale = math.min(scale, 1.0)\n\tend\n\tstate.impactToken += 1\n')
j = rep(j, '\timpactTint.Saturation = math.clamp(impactTint.Saturation * scale, -0.6, 0.1)\n',
 '\timpactTint.Saturation = math.clamp(impactTint.Saturation * scale, -0.6, 0.1)\n\t-- Pickaxe feel pass 82: on a phone the full-screen flash and tint stay light so they do not cover the view.\n\tif onPhone then\n\t\timpactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, 0.62)\n\t\timpactTint.Brightness = math.min(impactTint.Brightness, 0.04)\n\t\timpactTint.Contrast = math.min(impactTint.Contrast, 0.20)\n\tend\n')
j = rep(j, '\t\tbarWidth = barWidth * (1 + impactBarPop)\n\t\tbarHeight = barHeight * (1 + impactBarPop)\n',
 '\t\tbarWidth = barWidth * (1 + impactBarPop)\n\t\tbarHeight = barHeight * (1 + impactBarPop)\n\t\t-- Pickaxe feel pass 82: on a phone the hit bar stays capped to the middle of the screen and thick enough to read.\n\t\tif onPhone then\n\t\t\tbarWidth = math.min(barWidth, 0.62)\n\t\t\tbarHeight = math.max(barHeight, 0.012)\n\t\tend\n')
j = rep(j, '\tlastSwingWall = nil,\n\timpactFrame = nil,\n\tslashFrame = nil,\n',
 '\tlastSwingWall = nil,\n\timpactFrame = nil,\n\tslashFrame = nil,\n\t-- Pickaxe feel pass 82: touch drag memory so a swipe over the screen never starts a swing arc.\n\ttouchId = nil,\n\ttouchStart = nil,\n\ttouchDragging = false,\n')
j = rep(j, '\tstate.lastSwingWall = nil\n\tstate.impactFrame = nil\n\tstate.slashFrame = nil\n\ttable.clear(seamHits)\n',
 '\tstate.lastSwingWall = nil\n\tstate.impactFrame = nil\n\tstate.slashFrame = nil\n\t-- Pickaxe feel pass 82: a look reset also clears any touch drag memory.\n\tstate.touchId = nil\n\tstate.touchStart = nil\n\tstate.touchDragging = false\n\ttable.clear(seamHits)\n')
j = rep(j, '\tstate.lastSwingWall = nil\n\tstate.impactFrame = nil\n\tstate.slashFrame = nil\n\t-- Pickaxe feel pass 78: putting the tool away also clears the break flag',
 '\tstate.lastSwingWall = nil\n\tstate.impactFrame = nil\n\tstate.slashFrame = nil\n\t-- Pickaxe feel pass 82: putting the tool away clears touch drag memory too.\n\tstate.touchId = nil\n\tstate.touchStart = nil\n\tstate.touchDragging = false\n\t-- Pickaxe feel pass 78: putting the tool away also clears the break flag')
j = rep(j, '''local function swingSlash()
\t-- Pickaxe feel pass 80: a bare hand or a tool with no exact tier key makes no swing-start arc and stays silent.
\tif tierKeyInHand() == nil then
\t\treturn
\tend
''',
 '''local function swingSlash()
\t-- Pickaxe feel pass 80: a bare hand or a tool with no exact tier key makes no swing-start arc and stays silent.
\tif tierKeyInHand() == nil then
\t\treturn
\tend
\t-- Pickaxe feel pass 82: a drag over the screen never starts a swing arc.
\tif state.touchDragging == true then
\t\treturn
\tend
''')
j = rep(j, '''\tstate.lastSwingFrame = nil
\tstate.lastSwingWall = nil
\tstate.impactFrame = nil
\tstate.slashFrame = nil
\tlocal humanoid = character:FindFirstChildOfClass("Humanoid")
''',
 '''\tstate.lastSwingFrame = nil
\tstate.lastSwingWall = nil
\tstate.impactFrame = nil
\tstate.slashFrame = nil
\t-- Pickaxe feel pass 82: a new life starts with no old touch drag memory, so the first tap is clean.
\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tlocal humanoid = character:FindFirstChildOfClass("Humanoid")
''')
j = rep(j, '''\t\tif type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then
\t\t\treturn
\t\tend
\t\t-- Pickaxe feel pass 81: frames while the combo is idle are not swing frames and clear the frame memory instead of arming a late arc.
''',
 '''\t\tif type(frame) ~= "number" or frame ~= frame or frame < 0 or math.abs(frame) == math.huge then
\t\t\treturn
\t\tend
\t\t-- Pickaxe feel pass 82: a touch drag clears the frame memory and never starts an arc.
\t\tif state.touchDragging == true then
\t\t\tstate.lastSwingFrame = nil
\t\t\tstate.lastSwingWall = nil
\t\t\treturn
\t\tend
\t\t-- Pickaxe feel pass 81: frames while the combo is idle are not swing frames and clear the frame memory instead of arming a late arc.
''')
j = rep(j, '''\tfor _, child in ipairs(character:GetChildren()) do
\t\t-- Pickaxe feel pass 79: only a pickaxe binds on join and a swapped tier clears the old look first.
''',
 '''\t-- Pickaxe feel pass 82: a touch drag over the screen never starts an arc; touch only clears this memory, swings still come from HG_ComboPhase.
\tkeep(UserInputService.TouchStarted:Connect(function(input)
\t\tif typeof(input) ~= "Instance" then
\t\t\treturn
\t\tend
\t\tstate.touchId = input
\t\tstate.touchStart = if typeof(input.Position) == "Vector2" then input.Position else nil
\t\tstate.touchDragging = false
\tend))
\tkeep(UserInputService.TouchMoved:Connect(function(input)
\t\tif typeof(input) ~= "Instance" then
\t\t\treturn
\t\tend
\t\tif state.touchId ~= nil and input ~= state.touchId then
\t\t\treturn
\t\tend
\t\tlocal startPos = state.touchStart
\t\tlocal pos = input.Position
\t\tif typeof(startPos) == "Vector2" and typeof(pos) == "Vector2" and (pos - startPos).Magnitude > TOUCH_DRAG_SLOP then
\t\t\tstate.touchDragging = true
\t\t\tstate.lastSwingFrame = nil
\t\t\tstate.swingSlashDone = false
\t\tend
\tend))
\tkeep(UserInputService.TouchEnded:Connect(function(input)
\t\tif typeof(input) == "Instance" and (state.touchId == nil or input == state.touchId) then
\t\t\tstate.touchId = nil
\t\t\tstate.touchStart = nil
\t\t\tstate.touchDragging = false
\t\tend
\tend))
\tfor _, child in ipairs(character:GetChildren()) do
\t\t-- Pickaxe feel pass 79: only a pickaxe binds on join and a swapped tier clears the old look first.
''')
j = rep(j, 'print("[Juice] feel pass 81 ready: swing frame reader shared by watcher, arc and hit look; fresh frames after drops or late clicks start one arc; teleport, cancel and reset clear swing timing; spawn starts clean")\n',
 'print("[Juice] feel pass 81 ready: swing frame reader shared by watcher, arc and hit look; fresh frames after drops or late clicks start one arc; teleport, cancel and reset clear swing timing; spawn starts clean")\nprint("[Juice] feel pass 82 ready: phone layout scales hit number, slash arc, hit bar and flash; touch drag clears swing arming; touch swings use the same combo phase and swing frame as mouse; bare hand stays silent")\n')

carry.write_text(c)
juice.write_text(j)
for src, rel in [(carry, 'projects/hidden-gems/Client/PickaxeCarry.luau'), (juice, 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')]:
    shutil.copyfile(src, root / rel)
print('patched pass 82')
