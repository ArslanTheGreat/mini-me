import pathlib, shutil
root = pathlib.Path('/workspace/chats/df9d46f473eb8a6b41768b22')
j = root / 'projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau'
t = j.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

rep('''gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.DisplayOrder = 8
gui.Parent = playerGui
''', '''gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
-- Pickaxe feel pass 86: stay under the Boofy HUD, menus, talk box and card panel, and keep sibling z-order explicit.
gui.DisplayOrder = 4
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
gui.Parent = playerGui
''')
rep('''local impactTimes = {}

-- one folder for every part this file makes, so cleanup is one destroy
''', '''local impactTimes = {}

-- Pickaxe feel pass 86: quiet layer checks. A disabled own ScreenGui fails quietly; a destroyed own ScreenGui is rebuilt once, never Boofy's layers.
local function buildJuiceGui(): boolean
\tlocal ok = pcall(function()
\t\tif playerGui == nil then
\t\t\terror("no playerGui")
\t\tend
\t\tlocal existing = playerGui:FindFirstChild("HG_Juice")
\t\tif existing ~= nil and existing ~= gui and existing:IsA("ScreenGui") then
\t\t\texisting:Destroy()
\t\tend
\t\tgui = Instance.new("ScreenGui")
\t\tgui.Name = "HG_Juice"
\t\tgui.ResetOnSpawn = false
\t\tgui.IgnoreGuiInset = true
\t\tgui.DisplayOrder = 4
\t\tgui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
\t\tgui.Parent = playerGui
\t\timpactFrame = Instance.new("Frame")
\t\timpactFrame.Name = "HG_ImpactFrame"
\t\timpactFrame.Size = UDim2.fromScale(1, 1)
\t\timpactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)
\t\timpactFrame.BackgroundTransparency = 1
\t\timpactFrame.BorderSizePixel = 0
\t\timpactFrame.Visible = false
\t\timpactFrame.Active = false
\t\timpactFrame.Parent = gui
\t\timpactBar = Instance.new("Frame")
\t\timpactBar.Name = "HG_ImpactFrameBar"
\t\timpactBar.AnchorPoint = Vector2.new(0.5, 0.5)
\t\timpactBar.Position = UDim2.fromScale(0.5, 0.5)
\t\timpactBar.Size = UDim2.new(0.72, 0, 0.012, 0)
\t\timpactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)
\t\timpactBar.BackgroundTransparency = 1
\t\timpactBar.BorderSizePixel = 0
\t\timpactBar.Visible = false
\t\timpactBar.Active = false
\t\timpactBar.Parent = gui
\tend)
\treturn ok
end

local function guiReady(): boolean
\tlocal aliveOk, alive = pcall(function()
\t\treturn gui ~= nil and gui.Parent ~= nil
\tend)
\tif not aliveOk or not alive then
\t\tif not buildJuiceGui() then
\t\t\treturn false
\t\tend
\tend
\tlocal enabledOk, enabled = pcall(function()
\t\treturn gui ~= nil and gui.Parent ~= nil and gui.Enabled == true
\tend)
\treturn enabledOk and enabled == true
end

-- one folder for every part this file makes, so cleanup is one destroy
''')
# guards
rep('''local function slash(at: Vector3, colour: Color3)
\tif not Juice.on("slash") then
\t\treturn
\tend
\tif typeof(at) ~= "Vector3" then
\t\treturn
\tend
''', '''local function slash(at: Vector3, colour: Color3)
\tif not Juice.on("slash") then
\t\treturn
\tend
\t-- Pickaxe feel pass 86: a disabled or hidden own GUI fails quietly; no red error and the next hit after re-enable works.
\tif not guiReady() then
\t\treturn
\tend
\tif typeof(at) ~= "Vector3" then
\t\treturn
\tend
''')
rep('''local function impactFrameFlash()
\tif not Juice.on("impactFrames") then
\t\treturn
\tend
''', '''local function impactFrameFlash()
\tif not Juice.on("impactFrames") then
\t\treturn
\tend
\t-- Pickaxe feel pass 86: hit bar and flash fail quietly while the own GUI is disabled or missing, and come back after re-enable.
\tif not guiReady() then
\t\treturn
\tend
''')
rep('''local function floatNumber(at: Vector3, points: number, critical: boolean)
\tif not Juice.on("numbers") then
\t\treturn
\tend
''', '''local function floatNumber(at: Vector3, points: number, critical: boolean)
\tif not Juice.on("numbers") then
\t\treturn
\tend
\t-- Pickaxe feel pass 86: numbers fail quietly while the own GUI is disabled or missing; they return after re-enable.
\tif not guiReady() then
\t\treturn
\tend
''')
rep('''print("[Juice] feel pass 85 ready: panel hooks keep one wrapper, run original first, pass args and returns, rethrow errors, restore when idle; numbers keep newer same-frame hits and stay clear of bar and hotbar; ore hit shows 1")
''', '''print("[Juice] feel pass 85 ready: panel hooks keep one wrapper, run original first, pass args and returns, rethrow errors, restore when idle; numbers keep newer same-frame hits and stay clear of bar and hotbar; ore hit shows 1")
print("[Juice] feel pass 86 ready: HG_Juice stays below HUD and menus with sibling z-order, survives respawn, fails quietly when disabled and returns after re-enable, and rebuilds only its own layer when missing")
''')
j.write_text(t)
shutil.copyfile(j, root / 'projects/hidden-gems/Client/PickaxeJuiceClient.luau')
print('patched pass 86')
