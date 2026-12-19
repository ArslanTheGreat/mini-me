import pathlib, shutil

root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
carry = root / 'projects/hidden-gems-beta/src/client/PickaxeCarry.luau'
juice = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'

def rep(text, old, new, n=1):
    assert text.count(old) == n, (old[:70], text.count(old))
    return text.replace(old, new)

c = carry.read_text()
c = rep(c, 'PickaxeCarry.FEEL_PASS_82 = 82\n',
 'PickaxeCarry.FEEL_PASS_82 = 82\n-- Pickaxe feel pass 83: the phone flag is latched through an active swing and only a touch device with a phone-sized viewport counts as a phone.\nPickaxeCarry.FEEL_PASS_83 = 83\n')
c = rep(c, '''\tlocal small = width > 0 and height > 0 and (math.min(width, height) <= minView or math.max(width, height) <= maxView)
\treturn (touch and (small or width <= 0 or height <= 0)) or small
end
''',
 '''\t-- Pickaxe feel pass 83: a phone needs touch input and a short side up to 480 or both sides up to 900; a small desktop window is not a phone.
\tlocal shortSide = width > 0 and height > 0 and math.min(width, height) <= minView
\tlocal bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView
\tlocal small = shortSide or bothSmall
\treturn touch and (small or width <= 0 or height <= 0)
end
''')
c = rep(c, '''\t-- Pickaxe feel pass 82: read the phone layout once per step so the carry rest can sit closer on a small touch screen.
\tst.phone = phoneNow()
\tlocal joint = resolve(st)
''',
 '''\t-- Pickaxe feel pass 82: read the phone layout once per step so the carry rest can sit closer on a small touch screen.
\t-- Pickaxe feel pass 83: keep the phone layout latched through an active swing so carry and juice cannot disagree mid-swing.
\tlocal phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)
\tif phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == "boolean" then
\t\tst.phone = st.phone == true
\telse
\t\tst.phone = phoneNow()
\tend
\tlocal joint = resolve(st)
''')
c = rep(c, 'print("[Carry] feel pass 82 ready: phone layout flag, compact shoulder rest on small touch screens, no input listeners, same swing attributes as mouse")\n',
 'print("[Carry] feel pass 82 ready: phone layout flag, compact shoulder rest on small touch screens, no input listeners, same swing attributes as mouse")\nprint("[Carry] feel pass 83 ready: phone needs touch and a phone viewport, layout latches through an active swing, phone flag recomputes after idle and clears with carry flags")\n')

j = juice.read_text()
j = rep(j, 'local TOUCH_DRAG_SLOP = 18\n',
 '''local TOUCH_DRAG_SLOP = 18
-- Pickaxe feel pass 83: a lost touch is cleared after this many seconds; the phone layout table records the pass 82 floors and caps.
local TOUCH_LOST_SECONDS = 0.75
local PHONE_LAYOUT = {
\tnumberMin = 32,
\tarcRadiusMin = 1.8,
\tarcThicknessMin = 0.20,
\tflashTransparencyMin = 0.62,
\ttintBrightnessMax = 0.04,
\ttintContrastMax = 0.20,
\tbarWidthMax = 0.62,
\tbarHeightMin = 0.012,
}
''')
j = rep(j, '''local function phoneNow(): boolean
\tlocal touch = false
''',
 '''local function phoneNow(): boolean
\t-- Pickaxe feel pass 83: Carry owns HG_PickCarryPhone during play, so carry and juice share one layout state mid-swing.
\tlocal character = player.Character
\tif character ~= nil and typeof(character) == "Instance" then
\t\tlocal shared = character:GetAttribute("HG_PickCarryPhone")
\t\tif type(shared) == "boolean" then
\t\t\treturn shared
\t\tend
\tend
\tlocal touch = false
''')
j = rep(j, '''\tlocal small = width > 0 and height > 0 and (math.min(width, height) <= 480 or math.max(width, height) <= 900)
\treturn (touch and (small or width <= 0 or height <= 0)) or small
end
''',
 '''\t-- Pickaxe feel pass 83: a phone needs touch input and a short side up to 480 or both sides up to 900; a small desktop window is not a phone.
\tlocal shortSide = width > 0 and height > 0 and math.min(width, height) <= 480
\tlocal bothSmall = width > 0 and height > 0 and width <= 900 and height <= 900
\tlocal small = shortSide or bothSmall
\treturn touch and (small or width <= 0 or height <= 0)
end
''')
j = rep(j, '''\ttouchId = nil,
\ttouchStart = nil,
\ttouchDragging = false,
\timpactToken = 0,
''',
 '''\ttouchId = nil,
\ttouchStart = nil,
\ttouchDragging = false,
\ttouchWall = nil,
\timpactToken = 0,
''')
j = rep(j, '''local function close(list)
''',
 '''-- Pickaxe feel pass 83: one place to clear every touch drag field so a lost, cancelled or second-finger touch cannot stick.
local function clearTouchMemory()
\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tstate.touchWall = nil
end

-- Pickaxe feel pass 83: a primary touch with no event for TOUCH_LOST_SECONDS is treated as lost; the next swing is not blocked.
local function clearStaleTouch(): boolean
\tif state.touchId == nil then
\t\treturn false
\tend
\tlocal wall = state.touchWall
\tif type(wall) ~= "number" or wall ~= wall or math.abs(wall) == math.huge or (os.clock() - wall) > TOUCH_LOST_SECONDS then
\t\tclearTouchMemory()
\t\tstate.lastSwingFrame = nil
\t\treturn true
\tend
\treturn false
end

local function close(list)
''')
j = rep(j, '''\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\ttable.clear(seamHits)
''',
 '''\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tstate.touchWall = nil
\ttable.clear(seamHits)
''')
j = rep(j, '''\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\t-- Pickaxe feel pass 78: putting the tool away also clears the break flag and break-hit flag so no stale break cue survives.
''',
 '''\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tstate.touchWall = nil
\tstate.touchWall = nil
\t-- Pickaxe feel pass 78: putting the tool away also clears the break flag
''')
j = rep(j, '''\t-- Pickaxe feel pass 82: a drag over the screen never starts a swing arc.
\tif state.touchDragging == true then
\t\treturn
\tend
''',
 '''\t-- Pickaxe feel pass 83: a stale or lost touch is cleared first so it cannot block the next swing.
\tclearStaleTouch()
\t-- Pickaxe feel pass 82: a drag over the screen never starts a swing arc.
\tif state.touchDragging == true then
\t\treturn
\tend
''')
j = rep(j, '''\tlabel.TextSize = if critical then criticalSize else numberSize
\tlabel.TextColor3 = if critical then criticalColour() else Color3.fromRGB(246, 240, 230)
''',
 '''\tlabel.TextSize = if critical then criticalSize else numberSize
\t-- Pickaxe feel pass 83: every hit number on a phone keeps the readable floor, not only the pooled label at creation.
\tif phoneNow() then
\t\tlabel.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)
\tend
\tlabel.TextColor3 = if critical then criticalColour() else Color3.fromRGB(246, 240, 230)
''')
j = rep(j, '''\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tlocal humanoid = character:FindFirstChildOfClass("Humanoid")
''',
 '''\tstate.touchId = nil
\tstate.touchStart = nil
\tstate.touchDragging = false
\tstate.touchWall = nil
\tlocal humanoid = character:FindFirstChildOfClass("Humanoid")
''')
j = rep(j, '''\t\t-- Pickaxe feel pass 82: a touch drag clears the frame memory and never starts an arc.
\t\tif state.touchDragging == true then
''',
 '''\t\t-- Pickaxe feel pass 83: a lost touch clears itself before the drag guard so no stale drag blocks a fresh frame.
\t\tclearStaleTouch()
\t\t-- Pickaxe feel pass 82: a touch drag clears the frame memory and never starts an arc.
\t\tif state.touchDragging == true then
''')
old_handlers = '''\t-- Pickaxe feel pass 82: a touch drag over the screen never starts an arc; touch only clears this memory, swings still come from HG_ComboPhase.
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
'''
new_handlers = '''\t-- Pickaxe feel pass 82: a touch drag over the screen never starts an arc; touch only clears this memory, swings still come from HG_ComboPhase.
\t-- Pickaxe feel pass 83: a second finger never replaces the first drag, a lost touch times out, and focus loss clears touch memory.
\tkeep(UserInputService.TouchStarted:Connect(function(input)
\t\tif typeof(input) ~= "Instance" then
\t\t\treturn
\t\tend
\t\tclearStaleTouch()
\t\tif state.touchId ~= nil and input ~= state.touchId then
\t\t\treturn
\t\tend
\t\tstate.touchId = input
\t\tstate.touchStart = if typeof(input.Position) == "Vector2" then input.Position else nil
\t\tstate.touchDragging = false
\t\tstate.touchWall = os.clock()
\tend))
\tkeep(UserInputService.TouchMoved:Connect(function(input)
\t\tif typeof(input) ~= "Instance" then
\t\t\treturn
\t\tend
\t\tclearStaleTouch()
\t\tif state.touchId ~= nil and input ~= state.touchId then
\t\t\treturn
\t\tend
\t\tif state.touchId == nil then
\t\t\treturn
\t\tend
\t\tstate.touchWall = os.clock()
\t\tlocal startPos = state.touchStart
\t\tlocal pos = input.Position
\t\tif typeof(startPos) == "Vector2" and typeof(pos) == "Vector2" and (pos - startPos).Magnitude > TOUCH_DRAG_SLOP then
\t\t\tstate.touchDragging = true
\t\t\tstate.lastSwingFrame = nil
\t\t\tstate.swingSlashDone = false
\t\tend
\tend))
\tkeep(UserInputService.TouchEnded:Connect(function(input)
\t\tif typeof(input) ~= "Instance" then
\t\t\treturn
\t\tend
\t\tclearStaleTouch()
\t\tif state.touchId ~= nil and input ~= state.touchId then
\t\t\treturn
\t\tend
\t\tstate.touchId = nil
\t\tstate.touchStart = nil
\t\tstate.touchDragging = false
\t\tstate.touchWall = nil
\tend))
\tkeep(UserInputService.WindowFocusReleased:Connect(function()
\t\t-- Pickaxe feel pass 83: losing window focus clears touch drag memory so no stuck drag blocks the next swing.
\t\tclearTouchMemory()
\t\tstate.lastSwingFrame = nil
\tend))
'''
j = rep(j, old_handlers, new_handlers)
j = rep(j, 'print("[Juice] feel pass 82 ready: phone layout scales hit number, slash arc, hit bar and flash; touch drag clears swing arming; touch swings use the same combo phase and swing frame as mouse; bare hand stays silent")\n',
 'print("[Juice] feel pass 82 ready: phone layout scales hit number, slash arc, hit bar and flash; touch drag clears swing arming; touch swings use the same combo phase and swing frame as mouse; bare hand stays silent")\nprint("[Juice] feel pass 83 ready: phone layout shares HG_PickCarryPhone, small desktop is not a phone, phone floors apply per hit number, second finger and lost touch clear cleanly, focus loss resets touch memory")\n')

carry.write_text(c)
juice.write_text(j)
for src, rel in [(carry, 'projects/hidden-gems/Client/PickaxeCarry.luau'), (juice, 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')]:
    shutil.copyfile(src, root / rel)
print('patched pass 83')
