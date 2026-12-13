local fs = require("@lune/fs")
local roblox = require("@lune/roblox")
local nodes = roblox.deserializeModel(fs.readFile("/tmp/lunework/clip.rbxmx"))
local ok, enc = pcall(function() return roblox.serializeModel(nodes) end)
print("serializeModel(nodes) ok", ok, ok and #enc or enc)
if ok then fs.writeFile("/tmp/lunework/clip.rbxm", enc) end
