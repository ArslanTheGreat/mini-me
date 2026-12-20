
local realTypeof = typeof
typeof = function(x)
  if type(x) == "table" and rawget(x, "__isInstance") then return "Instance" end
  if type(x) == "table" and rawget(x, "__kind") then return x.__kind end
  return realTypeof(x)
end
local function makeStub(name)
  return setmetatable({}, {__index=function(_, key) return makeStub(name .. "." .. tostring(key)) end})
end
local Color3 = {}
Color3.fromRGB = function(r, g, b) return { __kind = "Color3", R = r/255, G = g/255, B = b/255, r = r, g = g, b = b } end
Color3.new = function(r, g, b) return { __kind = "Color3", R = r, G = g, B = b, r = r*255, g = g*255, b = b*255 } end
local ColorSequence = { new = function(...) return { __kind = "ColorSequence", args = {...} } end }
local NumberSequenceKeypoint = { new = function(t, v) return { t = t, v = v } end }
local NumberSequence = { new = function(a, b) return { __kind = "NumberSequence", a = a, b = b } end }
local UDim = { new = function(s, o) return { __kind = "UDim", s = s, o = o } end }
local UDim2 = {}
UDim2.fromOffset = function(x, y) return { __kind = "UDim2", xs = 0, xo = x, ys = 0, yo = y } end
UDim2.fromScale = function(x, y) return { __kind = "UDim2", xs = x, xo = 0, ys = y, yo = 0 } end
UDim2.new = function(xs, xo, ys, yo) return { __kind = "UDim2", xs = xs, xo = xo, ys = ys, yo = yo } end
local Vector2 = {}
Vector2.new = function(x, y) return { __kind = "Vector2", X = x, Y = y } end
local Vector3 = {}
Vector3.new = function(x, y, z) return { __kind = "Vector3", X = x, Y = y, Z = z } end
local function enumTable(name)
  return setmetatable({}, {__index=function(_, key) return { __kind = "EnumItem", Name = name .. "." .. tostring(key), Value = tostring(key) } end})
end
local Enum = setmetatable({}, {__index=function(_, key) return enumTable(tostring(key)) end})
local Instance = {}
local function newInstance(className)
  local inst
  local methods = {}
  local props = { ClassName = className, children = {}, attributes = {}, Name = "", Visible = true, BackgroundTransparency = 0, BorderSizePixel = 0, ZIndex = 1, Text = "", TextSize = 12, Font = Enum.Font.BuilderSans, TextWrapped = false, TextTruncate = Enum.TextTruncate.AtEnd, TextXAlignment = Enum.TextXAlignment.Left, TextYAlignment = Enum.TextYAlignment.Center, TextScaled = false, Rotation = 0, ClipsDescendants = false, ImageTransparency = 0, IsLoaded = true, AnchorPoint = Vector2.new(0, 0), Position = UDim2.fromOffset(0, 0), Size = UDim2.fromOffset(0, 0), BackgroundColor3 = Color3.fromRGB(0,0,0) }
  inst = setmetatable({ __isInstance = true, _props = props, _children = {}, _methods = methods }, {
    __index = function(self, key)
      if key == "children" then return rawget(self, "children") end
      local p = rawget(self, "_props")
      if p and p[key] ~= nil then return p[key] end
      local m = rawget(self, "_methods")
      if m[key] then return m[key] end
      return nil
    end,
    __newindex = function(self, key, value)
      local p = rawget(self, "_props")
      if key == "Parent" then
        local old = p.Parent
        if old and old._children then
          for i, c in ipairs(old._children) do if c == self then table.remove(old._children, i) break end end
        end
        p.Parent = value
        if value and value._children then table.insert(value._children, self) end
        return
      end
      p[key] = value
    end,
  })
  rawset(inst, "_children", props.children)
  pcall(function() rawset(inst, "ClassName", className) end)
  methods.SetAttribute = function(self, k, v) rawget(self, "_props").attributes[k] = v end
  methods.GetAttribute = function(self, k) return rawget(self, "_props").attributes[k] end
  methods.GetChildren = function(self) local out = {} for _, c in ipairs(rawget(self, "_children")) do table.insert(out, c) end return out end
  methods.GetDescendants = function(self) local out = {} for _, c in ipairs(rawget(self, "_children")) do table.insert(out, c); for _, d in ipairs(c:GetDescendants()) do table.insert(out, d) end end return out end
  methods.IsA = function(self, cls)
    local cn = rawget(self, "_props").ClassName
    if cls == cn then return true end
    if cls == "GuiObject" then return cn == "Frame" or cn == "TextLabel" or cn == "ImageLabel" or cls == cn end
    return false
  end
  methods.Destroy = function(self)
    local p = rawget(self, "_props").Parent
    if p and p._children then for i, c in ipairs(rawget(p, "_children")) do if c == self then table.remove(rawget(p, "_children"), i) break end end end
    rawget(self, "_props").Parent = nil
  end
  methods.FindFirstChild = function(self, name) for _, c in ipairs(rawget(self, "_children")) do if rawget(c, "_props").Name == name then return c end end return nil end
  methods.ClearAllChildren = function(self) for _, c in ipairs(rawget(self, "_children")) do c:Destroy() end table.clear(rawget(self, "_children")) end
  methods.GetPropertyChangedSignal = function(self, prop) return { Connect = function() return { Disconnect = function() end } end } end
  methods.TweenSize = function() end
  return inst
end
Instance.new = function(cls)
  if cls == "Frame" or cls == "TextLabel" or cls == "ImageLabel" then return newInstance(cls) end
  return newInstance(cls)
end
local RosterMock = { byId = {}, all = {} }
local function requireHandle(x)
  if x == "ROSTER_HANDLE" then return RosterMock end
  if x == "TREE_HANDLE" then return { byId = function() return nil end } end
  return {}
end
require = requireHandle
local RS = { WaitForChild = function(self, name)
  if name == "Shared" then
    return { WaitForChild = function(self2, name2)
      if name2 == "Roster" then return "ROSTER_HANDLE" end
      if name2 == "TreeRoute" then return "TREE_HANDLE" end
      return makeStub(name2)
    end }
  end
  return makeStub(name)
end }
local game = { GetService = function(self, name)
  if name == "ReplicatedStorage" then return RS end
  if name == "TextService" then return TextService end
  if name == "ContentProvider" then return { PreloadAsync = function() end } end
  return makeStub(name)
end }
local script = { Parent = { WaitForChild = function(self, name) return name end } }
local function textWidth(text, size, font)
  local bold = string.find(tostring(font and font.Name or ""), "Bold") ~= nil or string.find(tostring(font and font.Name or ""), "ExtraBold") ~= nil
  local units = 0
  for len in string.gmatch(tostring(text), ".") do
    if string.find(" ilI1.,'|:;!", len, 1, true) then units += 3.1
    elseif string.find("mwMW@", len, 1, true) then units += 8.8
    elseif string.upper(len) == len and string.lower(len) ~= len then units += 7.0
    elseif len == " " or len == "-" then units += 3.4
    else units += 5.6 end
  end
  return units * size / 12.0 * (if bold then 1.06 else 1.0)
end
local function wrap(text, width)
  local words = {}
  for w in string.gmatch(text, "%S+") do table.insert(words, w) end
  if #words == 0 then return {} end
  local lines = { words[1] }
  for i = 2, #words do
    local trial = lines[#lines] .. " " .. words[i]
    if textWidth(trial, 100, nil) * 0 <= width then lines[#lines] = trial else table.insert(lines, words[i]) end
  end
  return lines
end
TextService = {}
TextService.GetTextSize = function(self, text, size, font, bounds)
  local maxW = bounds and bounds.X or 1000
  local bold = string.find(tostring(font and font.Name or ""), "Bold") ~= nil or string.find(tostring(font and font.Name or ""), "ExtraBold") ~= nil
  local function tw(s)
    local units = 0
    for ch in string.gmatch(s, ".") do
      if string.find(" ilI1.,'|:;!", ch, 1, true) then units += 3.1
      elseif string.find("mwMW@", ch, 1, true) then units += 8.8
      elseif string.upper(ch) == ch and string.lower(ch) ~= ch then units += 7.0
      elseif ch == " " or ch == "-" then units += 3.4
      else units += 5.6 end
    end
    return units * size / 12.0 * (if bold then 1.06 else 1.0)
  end
  if maxW >= 999 then return Vector2.new(tw(tostring(text)), size * 1.2) end
  local words = {}
  for w in string.gmatch(tostring(text), "%S+") do table.insert(words, w) end
  local lines = {}
  if #words == 0 then return Vector2.new(0, size * 1.2) end
  lines = { words[1] }
  for i = 2, #words do
    local trial = lines[#lines] .. " " .. words[i]
    if tw(trial) <= maxW then lines[#lines] = trial else table.insert(lines, words[i]) end
  end
  local widest = 0
  for _, line in ipairs(lines) do widest = math.max(widest, tw(line)) end
  return Vector2.new(widest, #lines * size * 1.2)
end
local task = { spawn = function(fn) pcall(fn) end }

